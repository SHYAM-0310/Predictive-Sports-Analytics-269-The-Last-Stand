import numpy as np
import pandas as pd
from typing import Dict, List, Any
from app.models.schemas import WinProbabilityRequest, MomentumRequest

class FeatureEngineer:
    """Feature engineering for cricket ML models"""
    
    def extract_win_prob_features(self, request: WinProbabilityRequest) -> np.ndarray:
        """Extract features for win probability prediction"""
        
        match_input = request.match_input
        features = []
        
        # Basic match features
        features.append(match_input.current_score)
        features.append(match_input.wickets_lost)
        features.append(match_input.overs_completed)
        features.append(request.run_rate)
        
        # Innings type (0 for first, 1 for second)
        features.append(1 if match_input.innings_type == "second" else 0)
        
        # Target-related features (for second innings)
        if match_input.innings_type == "second" and match_input.target:
            runs_needed = match_input.target - match_input.current_score
            overs_left = 50 - match_input.overs_completed
            features.append(runs_needed)
            features.append(overs_left)
            features.append(request.required_run_rate or 0)
            features.append(runs_needed / max(overs_left, 0.1))  # Required RR
        else:
            features.extend([0, 50, 0, 0])  # Placeholder values
        
        # Match phase features
        features.append(1 if match_input.match_phase == "powerplay" else 0)
        features.append(1 if match_input.match_phase == "middle_overs" else 0)
        features.append(1 if match_input.match_phase == "death_overs" else 0)
        
        # Wickets remaining
        features.append(10 - match_input.wickets_lost)
        
        # Run rate ratios
        if match_input.innings_type == "second" and request.required_run_rate:
            features.append(request.run_rate / max(request.required_run_rate, 0.1))
        else:
            features.append(1.0)
        
        # Pressure indicators
        features.append(self._calculate_pressure_score(match_input))
        
        return np.array(features).reshape(1, -1)
    
    def extract_momentum_features(self, request: MomentumRequest) -> np.ndarray:
        """Extract features for momentum prediction"""
        
        features = []
        
        # Recent scoring pattern
        if request.last_5_overs_runs:
            features.append(np.mean(request.last_5_overs_runs))
            features.append(np.std(request.last_5_overs_runs))
            features.append(max(request.last_5_overs_runs))
            features.append(min(request.last_5_overs_runs))
        else:
            features.extend([6, 2, 10, 2])  # Default values
        
        # Event-based features
        recent_wickets = sum(1 for event in request.recent_events 
                           if event.get('event_type') == 'wicket')
        recent_boundaries = sum(1 for event in request.recent_events 
                              if event.get('event_type') in ['boundary', 'six'])
        
        features.append(recent_wickets)
        features.append(recent_boundaries)
        
        # Match state features
        features.append(request.match_input.current_score)
        features.append(request.match_input.wickets_lost)
        features.append(request.match_input.overs_completed)
        
        return np.array(features).reshape(1, -1)
    
    def extract_partnership_features(self, batsman1_scores: List[int], 
                                   batsman2_scores: List[int],
                                   match_context: Dict[str, Any]) -> np.ndarray:
        """Extract features for partnership prediction"""
        
        features = []
        
        # Batsman 1 features
        if batsman1_scores:
            features.append(np.mean(batsman1_scores))
            features.append(np.std(batsman1_scores))
            features.append(max(batsman1_scores))
        else:
            features.extend([25, 15, 50])  # Default values
        
        # Batsman 2 features
        if batsman2_scores:
            features.append(np.mean(batsman2_scores))
            features.append(np.std(batsman2_scores))
            features.append(max(batsman2_scores))
        else:
            features.extend([25, 15, 50])  # Default values
        
        # Match context
        features.append(match_context.get('overs_completed', 0))
        features.append(match_context.get('wickets_lost', 0))
        features.append(match_context.get('current_score', 0))
        
        # Partnership compatibility (simplified)
        if batsman1_scores and batsman2_scores:
            compatibility = 1 - abs(np.mean(batsman1_scores) - np.mean(batsman2_scores)) / 50
            features.append(max(0, compatibility))
        else:
            features.append(0.5)
        
        return np.array(features).reshape(1, -1)
    
    def _calculate_pressure_score(self, match_input) -> float:
        """Calculate pressure score based on match situation"""
        
        pressure = 0.0
        
        # Wicket pressure
        wicket_pressure = match_input.wickets_lost / 10
        pressure += wicket_pressure * 0.4
        
        # Over pressure (death overs)
        if match_input.overs_completed > 40:
            over_pressure = (match_input.overs_completed - 40) / 10
            pressure += over_pressure * 0.3
        
        # Target pressure (for second innings)
        if match_input.innings_type == "second" and match_input.target:
            runs_needed = match_input.target - match_input.current_score
            overs_left = 50 - match_input.overs_completed
            
            if overs_left > 0:
                required_rr = runs_needed / overs_left
                if required_rr > 8:
                    pressure += 0.3
                elif required_rr > 6:
                    pressure += 0.2
        
        return min(1.0, pressure)
    
    def create_feature_names(self) -> List[str]:
        """Get feature names for model interpretation"""
        
        return [
            'current_score', 'wickets_lost', 'overs_completed', 'run_rate',
            'is_second_innings', 'runs_needed', 'overs_left', 'required_rr',
            'calculated_required_rr', 'is_powerplay', 'is_middle_overs',
            'is_death_overs', 'wickets_remaining', 'rr_ratio', 'pressure_score'
        ]