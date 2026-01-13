import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

class CricketDataGenerator:
    """Generate synthetic cricket match data for training ML models"""
    
    def __init__(self):
        self.teams = [
            'India', 'Australia', 'England', 'South Africa', 'New Zealand',
            'Pakistan', 'Sri Lanka', 'Bangladesh', 'West Indies', 'Afghanistan'
        ]
        
        self.venues = [
            'Lord\'s', 'MCG', 'Eden Gardens', 'Wankhede', 'The Oval',
            'SCG', 'Old Trafford', 'Headingley', 'Newlands', 'Gabba'
        ]
        
        self.players = self._generate_player_names()
    
    def _generate_player_names(self):
        """Generate realistic player names"""
        first_names = [
            'Virat', 'Steve', 'Joe', 'Kane', 'Babar', 'David', 'Ben', 'Quinton',
            'Rohit', 'Aaron', 'Jos', 'Trent', 'Shaheen', 'Pat', 'Jasprit',
            'Mitchell', 'Kagiso', 'Jofra', 'Mohammed', 'Rashid'
        ]
        
        last_names = [
            'Kohli', 'Smith', 'Root', 'Williamson', 'Azam', 'Warner', 'Stokes',
            'de Kock', 'Sharma', 'Finch', 'Buttler', 'Boult', 'Afridi',
            'Cummins', 'Bumrah', 'Starc', 'Rabada', 'Archer', 'Shami', 'Khan'
        ]
        
        players = []
        for _ in range(200):
            first = random.choice(first_names)
            last = random.choice(last_names)
            players.append(f"{first} {last}")
        
        return list(set(players))  # Remove duplicates
    
    def generate_matches_data(self, num_matches=1000):
        """Generate match-level data"""
        
        matches = []
        
        for match_id in range(1, num_matches + 1):
            match_date = datetime.now() - timedelta(days=random.randint(1, 1095))
            
            team1, team2 = random.sample(self.teams, 2)
            venue = random.choice(self.venues)
            
            # Simulate match result
            team1_score = random.randint(150, 400)
            team1_wickets = random.randint(3, 10)
            team1_overs = 50.0 if team1_wickets < 10 else random.uniform(35, 50)
            
            team2_score = random.randint(150, 400)
            team2_wickets = random.randint(3, 10)
            
            # Determine winner
            if team2_score > team1_score:
                winner = team2
                margin = f"{10 - team2_wickets} wickets"
            elif team1_score > team2_score:
                winner = team1
                margin = f"{team1_score - team2_score} runs"
            else:
                winner = "Tie"
                margin = "Tie"
            
            match = {
                'match_id': match_id,
                'date': match_date.strftime('%Y-%m-%d'),
                'team1': team1,
                'team2': team2,
                'venue': venue,
                'team1_score': team1_score,
                'team1_wickets': team1_wickets,
                'team1_overs': team1_overs,
                'team2_score': team2_score,
                'team2_wickets': team2_wickets,
                'team2_overs': 50.0 if team2_wickets < 10 else random.uniform(35, 50),
                'winner': winner,
                'margin': margin,
                'toss_winner': random.choice([team1, team2]),
                'toss_decision': random.choice(['bat', 'bowl'])
            }
            
            matches.append(match)
        
        return pd.DataFrame(matches)
    
    def generate_ball_by_ball_data(self, num_matches=100):
        """Generate detailed ball-by-ball data"""
        
        ball_data = []
        
        for match_id in range(1, num_matches + 1):
            # Generate two innings
            for innings in [1, 2]:
                self._generate_innings_data(match_id, innings, ball_data)
        
        return pd.DataFrame(ball_data)
    
    def _generate_innings_data(self, match_id, innings, ball_data):
        """Generate ball-by-ball data for one innings"""
        
        current_score = 0
        wickets_lost = 0
        
        batsman1 = random.choice(self.players)
        batsman2 = random.choice(self.players)
        
        for over in range(1, 51):  # 50 overs max
            if wickets_lost >= 10:
                break
            
            bowler = random.choice(self.players)
            
            for ball in range(1, 7):  # 6 balls per over
                if wickets_lost >= 10:
                    break
                
                # Simulate ball outcome
                outcome = self._simulate_ball_outcome(over, wickets_lost)
                
                runs = outcome['runs']
                is_wicket = outcome['wicket']
                extras = outcome['extras']
                
                current_score += runs + extras
                
                if is_wicket:
                    wickets_lost += 1
                    # New batsman comes in
                    if wickets_lost < 10:
                        batsman1 = random.choice(self.players)
                
                # Calculate win probability (simplified)
                if innings == 1:
                    win_prob = self._calculate_first_innings_win_prob(
                        current_score, wickets_lost, over + ball/6
                    )
                else:
                    target = random.randint(200, 350)  # Assume target
                    win_prob = self._calculate_second_innings_win_prob(
                        current_score, wickets_lost, over + ball/6, target
                    )
                
                ball_record = {
                    'match_id': match_id,
                    'innings': innings,
                    'over': over,
                    'ball': ball,
                    'batsman': batsman1,
                    'non_striker': batsman2,
                    'bowler': bowler,
                    'runs': runs,
                    'extras': extras,
                    'wicket': is_wicket,
                    'total_score': current_score,
                    'wickets_lost': wickets_lost,
                    'win_probability': win_prob,
                    'run_rate': current_score / (over + ball/6),
                    'required_run_rate': 0 if innings == 1 else max(0, (target - current_score) / max(50 - (over + ball/6), 0.1))
                }
                
                ball_data.append(ball_record)
    
    def _simulate_ball_outcome(self, over, wickets_lost):
        """Simulate outcome of a single ball"""
        
        # Adjust probabilities based on match phase
        if over <= 10:  # Powerplay
            dot_prob = 0.35
            single_prob = 0.35
            boundary_prob = 0.15
            six_prob = 0.05
            wicket_prob = 0.08
            extras_prob = 0.02
        elif over <= 40:  # Middle overs
            dot_prob = 0.45
            single_prob = 0.35
            boundary_prob = 0.10
            six_prob = 0.03
            wicket_prob = 0.05
            extras_prob = 0.02
        else:  # Death overs
            dot_prob = 0.25
            single_prob = 0.30
            boundary_prob = 0.20
            six_prob = 0.10
            wicket_prob = 0.12
            extras_prob = 0.03
        
        # Adjust for wickets lost
        if wickets_lost >= 7:
            dot_prob += 0.1
            wicket_prob += 0.05
        
        rand = random.random()
        
        if rand < extras_prob:
            return {'runs': 0, 'wicket': False, 'extras': random.choice([1, 2, 4])}
        elif rand < extras_prob + wicket_prob:
            return {'runs': 0, 'wicket': True, 'extras': 0}
        elif rand < extras_prob + wicket_prob + dot_prob:
            return {'runs': 0, 'wicket': False, 'extras': 0}
        elif rand < extras_prob + wicket_prob + dot_prob + single_prob:
            return {'runs': random.choice([1, 2, 3]), 'wicket': False, 'extras': 0}
        elif rand < extras_prob + wicket_prob + dot_prob + single_prob + boundary_prob:
            return {'runs': 4, 'wicket': False, 'extras': 0}
        else:
            return {'runs': 6, 'wicket': False, 'extras': 0}
    
    def _calculate_first_innings_win_prob(self, score, wickets, overs):
        """Calculate win probability for first innings"""
        
        current_rr = score / max(overs, 0.1)
        
        if current_rr >= 8:
            return 0.75
        elif current_rr >= 6:
            return 0.6
        elif current_rr >= 4:
            return 0.45
        else:
            return 0.3
    
    def _calculate_second_innings_win_prob(self, score, wickets, overs, target):
        """Calculate win probability for second innings"""
        
        runs_needed = target - score
        overs_left = 50 - overs
        wickets_left = 10 - wickets
        
        if runs_needed <= 0:
            return 1.0
        
        if overs_left <= 0 or wickets_left <= 0:
            return 0.0
        
        required_rr = runs_needed / overs_left
        
        if required_rr <= 4:
            base_prob = 0.8
        elif required_rr <= 6:
            base_prob = 0.6
        elif required_rr <= 8:
            base_prob = 0.4
        else:
            base_prob = 0.2
        
        wicket_factor = wickets_left / 10
        return base_prob * (0.5 + 0.5 * wicket_factor)
    
    def generate_player_stats(self):
        """Generate player statistics"""
        
        player_stats = []
        
        for player in self.players[:100]:  # Top 100 players
            stats = {
                'player_name': player,
                'matches_played': random.randint(50, 200),
                'runs_scored': random.randint(1000, 8000),
                'batting_average': random.uniform(25, 55),
                'strike_rate': random.uniform(80, 150),
                'centuries': random.randint(0, 25),
                'fifties': random.randint(5, 50),
                'wickets_taken': random.randint(0, 150),
                'bowling_average': random.uniform(20, 40),
                'economy_rate': random.uniform(4.5, 7.0),
                'player_type': random.choice(['Batsman', 'Bowler', 'All-rounder', 'Wicket-keeper'])
            }
            
            player_stats.append(stats)
        
        return pd.DataFrame(player_stats)
    
    def save_all_data(self, output_dir='../data'):
        """Generate and save all datasets"""
        
        os.makedirs(output_dir, exist_ok=True)
        
        print("Generating matches data...")
        matches_df = self.generate_matches_data(1000)
        matches_df.to_csv(f'{output_dir}/matches.csv', index=False)
        
        print("Generating ball-by-ball data...")
        ball_df = self.generate_ball_by_ball_data(200)
        ball_df.to_csv(f'{output_dir}/ball_by_ball.csv', index=False)
        
        print("Generating player stats...")
        players_df = self.generate_player_stats()
        players_df.to_csv(f'{output_dir}/players.csv', index=False)
        
        print(f"Data generation complete! Files saved to {output_dir}/")
        print(f"- matches.csv: {len(matches_df)} matches")
        print(f"- ball_by_ball.csv: {len(ball_df)} balls")
        print(f"- players.csv: {len(players_df)} players")

if __name__ == "__main__":
    generator = CricketDataGenerator()
    generator.save_all_data()