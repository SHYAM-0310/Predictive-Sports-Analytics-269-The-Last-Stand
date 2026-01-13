import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, mean_squared_error, r2_score
import xgboost as xgb
import joblib
import os
from datetime import datetime

class CricketMLTrainer:
    """Train ML models for cricket predictions"""
    
    def __init__(self, data_dir='../data', models_dir='../models'):
        self.data_dir = data_dir
        self.models_dir = models_dir
        os.makedirs(models_dir, exist_ok=True)
        
        # Load data
        self.load_data()
    
    def load_data(self):
        """Load training data"""
        try:
            self.ball_data = pd.read_csv(f'{self.data_dir}/ball_by_ball.csv')
            self.matches_data = pd.read_csv(f'{self.data_dir}/matches.csv')
            self.players_data = pd.read_csv(f'{self.data_dir}/players.csv')
            print("Data loaded successfully!")
        except FileNotFoundError as e:
            print(f"Data files not found: {e}")
            print("Please run generate_data.py first to create training data")
            return False
        return True
    
    def prepare_win_probability_features(self):
        """Prepare features for win probability model"""
        
        # Filter second innings data for win probability
        second_innings = self.ball_data[self.ball_data['innings'] == 2].copy()
        
        # Create features
        features = []
        targets = []
        
        for _, row in second_innings.iterrows():
            overs_completed = row['over'] + row['ball'] / 6
            
            feature_vector = [
                row['total_score'],
                row['wickets_lost'],
                overs_completed,
                row['run_rate'],
                row['required_run_rate'],
                10 - row['wickets_lost'],  # wickets remaining
                50 - overs_completed,      # overs remaining
                row['run_rate'] / max(row['required_run_rate'], 0.1),  # RR ratio
                1 if overs_completed <= 10 else 0,  # powerplay
                1 if 10 < overs_completed <= 40 else 0,  # middle overs
                1 if overs_completed > 40 else 0,  # death overs
                row['wickets_lost'] / 10,  # wicket pressure
                min(1, row['required_run_rate'] / 10)  # target pressure
            ]
            
            features.append(feature_vector)
            targets.append(row['win_probability'])
        
        return np.array(features), np.array(targets)
    
    def prepare_momentum_features(self):
        """Prepare features for momentum model"""
        
        features = []
        targets = []
        
        # Group by match and innings to calculate momentum
        for match_id in self.ball_data['match_id'].unique():
            match_balls = self.ball_data[self.ball_data['match_id'] == match_id]
            
            for innings in [1, 2]:
                innings_balls = match_balls[match_balls['innings'] == innings]
                
                if len(innings_balls) < 30:  # Need minimum balls for momentum calculation
                    continue
                
                for i in range(30, len(innings_balls)):
                    current_ball = innings_balls.iloc[i]
                    
                    # Last 5 overs data
                    last_30_balls = innings_balls.iloc[max(0, i-30):i]
                    
                    # Calculate momentum features
                    recent_runs = last_30_balls['runs'].sum()
                    recent_boundaries = len(last_30_balls[last_30_balls['runs'] >= 4])
                    recent_wickets = last_30_balls['wicket'].sum()
                    run_rate_trend = last_30_balls['runs'].rolling(10).mean().iloc[-1] if len(last_30_balls) >= 10 else 0
                    
                    feature_vector = [
                        recent_runs,
                        recent_boundaries,
                        recent_wickets,
                        run_rate_trend,
                        current_ball['total_score'],
                        current_ball['wickets_lost'],
                        current_ball['over'],
                        current_ball['run_rate']
                    ]
                    
                    # Calculate momentum target (simplified)
                    momentum_target = self._calculate_momentum_target(last_30_balls)
                    
                    features.append(feature_vector)
                    targets.append(momentum_target)
        
        return np.array(features), np.array(targets)
    
    def _calculate_momentum_target(self, recent_balls):
        """Calculate momentum target from recent balls"""
        
        if len(recent_balls) == 0:
            return 0.0
        
        # Simple momentum calculation
        runs_scored = recent_balls['runs'].sum()
        boundaries = len(recent_balls[recent_balls['runs'] >= 4])
        wickets = recent_balls['wicket'].sum()
        
        momentum = (runs_scored / 30) + (boundaries * 0.1) - (wickets * 0.2)
        return max(-1, min(1, momentum))
    
    def prepare_partnership_features(self):
        """Prepare features for partnership prediction"""
        
        features = []
        targets = []
        
        # Simulate partnership data
        for _ in range(1000):
            # Random partnership scenario
            batsman1_avg = np.random.uniform(20, 60)
            batsman2_avg = np.random.uniform(20, 60)
            overs_completed = np.random.uniform(0, 45)
            wickets_lost = np.random.randint(0, 8)
            current_score = np.random.randint(50, 300)
            
            feature_vector = [
                batsman1_avg,
                batsman2_avg,
                overs_completed,
                wickets_lost,
                current_score,
                (batsman1_avg + batsman2_avg) / 2,  # partnership strength
                1 if overs_completed > 40 else 0,   # death overs
                wickets_lost / 10                   # pressure
            ]
            
            # Target: runs in next 5 overs (simplified calculation)
            partnership_strength = (batsman1_avg + batsman2_avg) / 2
            base_runs = partnership_strength * 0.4
            
            if overs_completed > 40:  # Death overs boost
                base_runs *= 1.3
            
            target_runs = max(0, base_runs + np.random.normal(0, 5))
            
            features.append(feature_vector)
            targets.append(target_runs)
        
        return np.array(features), np.array(targets)
    
    def train_win_probability_model(self):
        """Train win probability prediction model"""
        
        print("Training win probability model...")
        
        X, y = self.prepare_win_probability_features()
        
        if len(X) == 0:
            print("No data available for win probability model")
            return None
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train ensemble model
        models = {
            'logistic': LogisticRegression(random_state=42),
            'random_forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'xgboost': xgb.XGBRegressor(n_estimators=100, random_state=42)
        }
        
        best_model = None
        best_score = 0
        
        for name, model in models.items():
            try:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
                
                # Convert to binary classification for scoring
                y_test_binary = (y_test > 0.5).astype(int)
                y_pred_binary = (y_pred > 0.5).astype(int)
                
                score = accuracy_score(y_test_binary, y_pred_binary)
                print(f"{name} accuracy: {score:.3f}")
                
                if score > best_score:
                    best_score = score
                    best_model = model
            except Exception as e:
                print(f"Error training {name}: {e}")
        
        if best_model:
            # Save model
            model_path = f'{self.models_dir}/win_probability_model.pkl'
            joblib.dump(best_model, model_path)
            print(f"Win probability model saved to {model_path}")
            print(f"Best accuracy: {best_score:.3f}")
        
        return best_model
    
    def train_momentum_model(self):
        """Train momentum prediction model"""
        
        print("Training momentum model...")
        
        X, y = self.prepare_momentum_features()
        
        if len(X) == 0:
            print("No data available for momentum model")
            return None
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train Random Forest Regressor
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"Momentum model - MSE: {mse:.3f}, R2: {r2:.3f}")
        
        # Save model
        model_path = f'{self.models_dir}/momentum_model.pkl'
        joblib.dump(model, model_path)
        print(f"Momentum model saved to {model_path}")
        
        return model
    
    def train_partnership_model(self):
        """Train partnership prediction model"""
        
        print("Training partnership model...")
        
        X, y = self.prepare_partnership_features()
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train XGBoost Regressor
        model = xgb.XGBRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"Partnership model - MSE: {mse:.3f}, R2: {r2:.3f}")
        
        # Save model
        model_path = f'{self.models_dir}/partnership_model.pkl'
        joblib.dump(model, model_path)
        print(f"Partnership model saved to {model_path}")
        
        return model
    
    def train_all_models(self):
        """Train all ML models"""
        
        print("Starting ML model training...")
        print(f"Training data: {len(self.ball_data)} balls from {self.ball_data['match_id'].nunique()} matches")
        
        models = {}
        
        # Train models
        models['win_probability'] = self.train_win_probability_model()
        models['momentum'] = self.train_momentum_model()
        models['partnership'] = self.train_partnership_model()
        
        # Save training metadata
        metadata = {
            'training_date': datetime.now().isoformat(),
            'data_size': len(self.ball_data),
            'num_matches': self.ball_data['match_id'].nunique(),
            'models_trained': list(models.keys())
        }
        
        import json
        with open(f'{self.models_dir}/training_metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print("Model training completed!")
        return models

if __name__ == "__main__":
    trainer = CricketMLTrainer()
    
    # Check if data exists, generate if not
    if not os.path.exists('../data/ball_by_ball.csv'):
        print("Training data not found. Generating synthetic data...")
        from generate_data import CricketDataGenerator
        generator = CricketDataGenerator()
        generator.save_all_data('../data')
    
    # Train models
    models = trainer.train_all_models()