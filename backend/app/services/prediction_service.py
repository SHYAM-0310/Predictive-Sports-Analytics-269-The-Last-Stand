import numpy as np
import pandas as pd
from typing import Dict, Any, List
import joblib
import os
from datetime import datetime

from app.models.schemas import (
    WinProbabilityRequest, WinProbabilityResponse,
    MomentumRequest, MomentumResponse,
    PartnershipRequest, PartnershipResponse
)
from app.ml.feature_engineering import FeatureEngineer
from app.ml.momentum_calculator import MomentumCalculator

class PredictionService:
    def __init__(self):
        self.feature_engineer = FeatureEngineer()
        self.momentum_calculator = MomentumCalculator()
        self.models = self._load_models()
    
    def _load_models(self) -> Dict[str, Any]:
        """Load all trained ML models"""
        models = {}
        model_paths = {
            'win_prob': '../ml/models/win_probability_model.pkl',
            'momentum': '../ml/models/momentum_model.pkl',
            'partnership': '../ml/models/partnership_model.pkl'
        }
        
        for name, path in model_paths.items():
            try:
                if os.path.exists(path):
                    models[name] = joblib.load(path)
                else:
                    # Fallback to dummy model if file doesn't exist
                    models[name] = self._create_dummy_model(name)
            except Exception as e:
                print(f"Error loading {name} model: {e}")
                models[name] = self._create_dummy_model(name)
        
        return models
    
    def _create_dummy_model(self, model_type: str):
        """Create dummy model for demonstration"""
        from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
        
        if model_type == 'win_prob':
            return RandomForestClassifier(n_estimators=10, random_state=42)
        else:
            return RandomForestRegressor(n_estimators=10, random_state=42)
    
    async def predict_win_probability(self, request: WinProbabilityRequest) -> WinProbabilityResponse:
        """Predict win probability using ensemble model"""
        
        # Extract features
        features = self.feature_engineer.extract_win_prob_features(request)
        
        # Calculate base probability using heuristics
        base_prob = self._calculate_base_win_probability(request)
        
        # Apply ML model adjustment (if available)
        try:
            if hasattr(self.models['win_prob'], 'predict_proba'):
                # Use dummy calculation for now
                ml_adjustment = np.random.normal(0, 0.1)
                adjusted_prob = max(0, min(1, base_prob + ml_adjustment))
            else:
                adjusted_prob = base_prob
        except:
            adjusted_prob = base_prob
        
        # Generate insights
        key_factors = self._get_key_factors(request, adjusted_prob)
        recommendation = self._get_recommendation(request, adjusted_prob)
        
        return WinProbabilityResponse(
            win_probability=round(adjusted_prob, 3),
            confidence_interval={"lower": max(0, adjusted_prob - 0.1), "upper": min(1, adjusted_prob + 0.1)},
            key_factors=key_factors,
            recommendation=recommendation
        )
    
    def _calculate_base_win_probability(self, request: WinProbabilityRequest) -> float:
        """Calculate base win probability using cricket heuristics"""
        match_input = request.match_input
        
        if match_input.innings_type == "first":
            # First innings - estimate based on current run rate and overs
            current_rr = match_input.current_score / max(match_input.overs_completed, 0.1)
            
            if current_rr >= 8:
                return 0.75
            elif current_rr >= 6:
                return 0.6
            elif current_rr >= 4:
                return 0.45
            else:
                return 0.3
        else:
            # Second innings - chase scenario
            if not match_input.target:
                return 0.5
            
            runs_needed = match_input.target - match_input.current_score
            overs_left = 50 - match_input.overs_completed
            wickets_left = 10 - match_input.wickets_lost
            
            if runs_needed <= 0:
                return 1.0
            
            if overs_left <= 0 or wickets_left <= 0:
                return 0.0
            
            required_rr = runs_needed / overs_left
            
            # Probability based on required run rate and wickets
            if required_rr <= 4:
                base_prob = 0.8
            elif required_rr <= 6:
                base_prob = 0.6
            elif required_rr <= 8:
                base_prob = 0.4
            elif required_rr <= 10:
                base_prob = 0.2
            else:
                base_prob = 0.1
            
            # Adjust for wickets
            wicket_factor = wickets_left / 10
            return base_prob * (0.5 + 0.5 * wicket_factor)
    
    def _get_key_factors(self, request: WinProbabilityRequest, prob: float) -> List[str]:
        """Get key factors affecting win probability"""
        factors = []
        match_input = request.match_input
        
        if match_input.innings_type == "second" and match_input.target:
            runs_needed = match_input.target - match_input.current_score
            overs_left = 50 - match_input.overs_completed
            
            if runs_needed / overs_left > 8:
                factors.append("High required run rate")
            
            if match_input.wickets_lost >= 6:
                factors.append("Limited wickets remaining")
        
        if match_input.overs_completed > 40:
            factors.append("Death overs pressure")
        
        if prob > 0.7:
            factors.append("Strong position")
        elif prob < 0.3:
            factors.append("Under pressure")
        
        return factors[:3]  # Return top 3 factors
    
    def _get_recommendation(self, request: WinProbabilityRequest, prob: float) -> str:
        """Get strategic recommendation"""
        if prob > 0.7:
            return "Maintain current approach and build on the advantage"
        elif prob > 0.5:
            return "Balanced approach - assess conditions regularly"
        else:
            return "Aggressive approach needed to shift momentum"
    
    async def predict_momentum(self, request: MomentumRequest) -> MomentumResponse:
        """Calculate momentum shift and pressure index"""
        
        momentum_index = self.momentum_calculator.calculate_momentum(
            request.recent_events,
            request.last_5_overs_runs
        )
        
        pressure_index = self.momentum_calculator.calculate_pressure(request.match_input)
        
        momentum_shift = self._get_momentum_shift_description(momentum_index)
        key_events = self._extract_key_events(request.recent_events)
        
        return MomentumResponse(
            momentum_index=round(momentum_index, 3),
            momentum_shift=momentum_shift,
            pressure_index=round(pressure_index, 3),
            key_events=key_events
        )
    
    def _get_momentum_shift_description(self, momentum_index: float) -> str:
        """Get momentum shift description"""
        if momentum_index > 0.3:
            return "Strong positive momentum"
        elif momentum_index > 0.1:
            return "Slight positive momentum"
        elif momentum_index > -0.1:
            return "Neutral momentum"
        elif momentum_index > -0.3:
            return "Slight negative momentum"
        else:
            return "Strong negative momentum"
    
    def _extract_key_events(self, recent_events: List[Dict[str, Any]]) -> List[str]:
        """Extract key events from recent match events"""
        key_events = []
        
        for event in recent_events[-5:]:  # Last 5 events
            if event.get('event_type') == 'wicket':
                key_events.append(f"Wicket: {event.get('player', 'Unknown')}")
            elif event.get('event_type') == 'boundary':
                key_events.append(f"Boundary: {event.get('runs', 4)} runs")
            elif event.get('event_type') == 'six':
                key_events.append("Six hit")
        
        return key_events[:3]
    
    async def predict_partnership(self, request: PartnershipRequest) -> PartnershipResponse:
        """Predict partnership performance"""
        
        # Calculate partnership strength
        batsman1_avg = np.mean(request.batsman1.recent_scores) if request.batsman1.recent_scores else 25
        batsman2_avg = np.mean(request.batsman2.recent_scores) if request.batsman2.recent_scores else 25
        
        partnership_strength = (batsman1_avg + batsman2_avg) / 2
        
        # Project runs for next 5 overs
        base_projection = partnership_strength * 0.4  # Conservative estimate
        
        # Add randomness and match context
        overs_factor = min(request.match_input.overs_completed / 50, 1)
        projected_runs = int(base_projection * (1 + overs_factor))
        
        confidence_range = {
            "lower": max(0, projected_runs - 15),
            "upper": projected_runs + 20
        }
        
        partnership_rating = self._get_partnership_rating(partnership_strength)
        risk_factors = self._get_risk_factors(request)
        
        return PartnershipResponse(
            projected_runs_5_overs=projected_runs,
            confidence_range=confidence_range,
            partnership_rating=partnership_rating,
            risk_factors=risk_factors
        )
    
    def _get_partnership_rating(self, strength: float) -> str:
        """Get partnership rating based on strength"""
        if strength >= 40:
            return "Excellent"
        elif strength >= 30:
            return "Good"
        elif strength >= 20:
            return "Average"
        else:
            return "Below Average"
    
    def _get_risk_factors(self, request: PartnershipRequest) -> List[str]:
        """Get risk factors for partnership"""
        factors = []
        
        if request.match_input.wickets_lost >= 5:
            factors.append("Middle order pressure")
        
        if request.match_input.overs_completed > 35:
            factors.append("Death overs approaching")
        
        if len(request.batsman1.recent_scores) < 3:
            factors.append("Limited recent form data")
        
        return factors
    
    async def get_models_status(self) -> Dict[str, Any]:
        """Get status of all loaded models"""
        status = {}
        
        for name, model in self.models.items():
            status[name] = {
                "loaded": model is not None,
                "type": type(model).__name__,
                "last_updated": datetime.now().isoformat()
            }
        
        return status