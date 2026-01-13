import numpy as np
from typing import List, Dict, Any
from app.models.schemas import MatchInput

class MomentumCalculator:
    """Calculate momentum and pressure indices for cricket matches"""
    
    def __init__(self):
        self.momentum_weights = {
            'boundary': 0.3,
            'six': 0.5,
            'wicket': -0.4,
            'dot_ball': -0.1,
            'single': 0.05,
            'double': 0.1,
            'triple': 0.15
        }
    
    def calculate_momentum(self, recent_events: List[Dict[str, Any]], 
                          last_5_overs_runs: List[int]) -> float:
        """Calculate momentum index (-1 to 1)"""
        
        # Event-based momentum
        event_momentum = self._calculate_event_momentum(recent_events)
        
        # Scoring momentum
        scoring_momentum = self._calculate_scoring_momentum(last_5_overs_runs)
        
        # Combine momentums with weights
        total_momentum = (event_momentum * 0.6 + scoring_momentum * 0.4)
        
        # Normalize to [-1, 1] range
        return max(-1, min(1, total_momentum))
    
    def _calculate_event_momentum(self, events: List[Dict[str, Any]]) -> float:
        """Calculate momentum from recent events"""
        
        if not events:
            return 0.0
        
        momentum = 0.0
        decay_factor = 0.9  # Recent events have more weight
        
        # Process events in reverse order (most recent first)
        for i, event in enumerate(reversed(events[-10:])):  # Last 10 events
            event_type = event.get('event_type', 'single')
            weight = self.momentum_weights.get(event_type, 0)
            
            # Apply decay factor
            weighted_impact = weight * (decay_factor ** i)
            momentum += weighted_impact
        
        return momentum
    
    def _calculate_scoring_momentum(self, last_5_overs_runs: List[int]) -> float:
        """Calculate momentum from scoring pattern"""
        
        if not last_5_overs_runs or len(last_5_overs_runs) < 2:
            return 0.0
        
        # Calculate trend in scoring
        runs = np.array(last_5_overs_runs)
        
        # Recent vs earlier comparison
        recent_avg = np.mean(runs[-2:]) if len(runs) >= 2 else runs[-1]
        earlier_avg = np.mean(runs[:-2]) if len(runs) > 2 else runs[0]
        
        # Momentum based on improvement
        if earlier_avg > 0:
            momentum = (recent_avg - earlier_avg) / max(earlier_avg, 1)
        else:
            momentum = recent_avg / 10  # Normalize
        
        # Normalize to reasonable range
        return max(-1, min(1, momentum))
    
    def calculate_pressure(self, match_input: MatchInput) -> float:
        """Calculate pressure index (0 to 1)"""
        
        pressure_components = []
        
        # Wicket pressure
        wicket_pressure = match_input.wickets_lost / 10
        pressure_components.append(wicket_pressure * 0.3)
        
        # Over pressure (increases in death overs)
        if match_input.overs_completed <= 10:
            over_pressure = 0.1  # Low pressure in powerplay
        elif match_input.overs_completed <= 40:
            over_pressure = 0.2  # Medium pressure in middle overs
        else:
            over_pressure = 0.5 + (match_input.overs_completed - 40) / 20
        
        pressure_components.append(over_pressure * 0.4)
        
        # Target pressure (for second innings)
        if match_input.innings_type == "second" and match_input.target:
            target_pressure = self._calculate_target_pressure(match_input)
            pressure_components.append(target_pressure * 0.3)
        else:
            # First innings pressure based on par score
            par_score = self._estimate_par_score(match_input.overs_completed)
            score_pressure = max(0, (par_score - match_input.current_score) / par_score)
            pressure_components.append(score_pressure * 0.2)
        
        total_pressure = sum(pressure_components)
        return max(0, min(1, total_pressure))
    
    def _calculate_target_pressure(self, match_input: MatchInput) -> float:
        """Calculate pressure from target chase situation"""
        
        runs_needed = match_input.target - match_input.current_score
        overs_left = 50 - match_input.overs_completed
        
        if overs_left <= 0:
            return 1.0 if runs_needed > 0 else 0.0
        
        required_rr = runs_needed / overs_left
        
        # Pressure increases with required run rate
        if required_rr <= 4:
            return 0.1
        elif required_rr <= 6:
            return 0.3
        elif required_rr <= 8:
            return 0.5
        elif required_rr <= 10:
            return 0.7
        else:
            return 0.9
    
    def _estimate_par_score(self, overs_completed: float) -> float:
        """Estimate par score for given overs in first innings"""
        
        # Simple par score estimation
        if overs_completed <= 10:
            return overs_completed * 6  # 6 RPO in powerplay
        elif overs_completed <= 40:
            return 60 + (overs_completed - 10) * 5  # 5 RPO in middle
        else:
            return 210 + (overs_completed - 40) * 8  # 8 RPO in death
    
    def get_momentum_description(self, momentum_index: float) -> str:
        """Get textual description of momentum"""
        
        if momentum_index > 0.5:
            return "Strong positive momentum"
        elif momentum_index > 0.2:
            return "Moderate positive momentum"
        elif momentum_index > -0.2:
            return "Neutral momentum"
        elif momentum_index > -0.5:
            return "Moderate negative momentum"
        else:
            return "Strong negative momentum"
    
    def get_pressure_description(self, pressure_index: float) -> str:
        """Get textual description of pressure"""
        
        if pressure_index < 0.2:
            return "Low pressure"
        elif pressure_index < 0.4:
            return "Moderate pressure"
        elif pressure_index < 0.6:
            return "High pressure"
        elif pressure_index < 0.8:
            return "Very high pressure"
        else:
            return "Extreme pressure"
    
    def calculate_clutch_factor(self, match_input: MatchInput, 
                              player_stats: Dict[str, Any]) -> float:
        """Calculate clutch factor for current situation"""
        
        # Base clutch requirement from match situation
        situation_clutch = 0.0
        
        # High pressure situations require more clutch
        pressure = self.calculate_pressure(match_input)
        situation_clutch += pressure * 0.5
        
        # Death overs increase clutch requirement
        if match_input.overs_completed > 40:
            situation_clutch += 0.3
        
        # Close chase increases clutch requirement
        if (match_input.innings_type == "second" and match_input.target and
            abs(match_input.target - match_input.current_score) < 30):
            situation_clutch += 0.2
        
        # Player's historical clutch performance (if available)
        player_clutch = player_stats.get('clutch_rating', 0.5)
        
        # Combine situation and player factors
        clutch_factor = (situation_clutch * 0.7 + player_clutch * 0.3)
        
        return max(0, min(1, clutch_factor))