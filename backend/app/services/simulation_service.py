import numpy as np
import pandas as pd
from typing import Dict, List, Any
import random
from concurrent.futures import ThreadPoolExecutor

from app.models.schemas import TargetSimulationRequest, TargetSimulationResponse

class SimulationService:
    def __init__(self):
        self.num_simulations = 10000
        
    async def simulate_target(self, request: TargetSimulationRequest) -> TargetSimulationResponse:
        """Run Monte Carlo simulation for target prediction"""
        
        simulated_scores = []
        
        # Run simulations in parallel for better performance
        with ThreadPoolExecutor(max_workers=4) as executor:
            batch_size = self.num_simulations // 4
            futures = []
            
            for _ in range(4):
                future = executor.submit(
                    self._run_simulation_batch,
                    request,
                    batch_size
                )
                futures.append(future)
            
            for future in futures:
                batch_scores = future.result()
                simulated_scores.extend(batch_scores)
        
        # Calculate statistics
        simulated_scores = np.array(simulated_scores)
        mean_score = float(np.mean(simulated_scores))
        
        percentiles = {
            "10th": int(np.percentile(simulated_scores, 10)),
            "25th": int(np.percentile(simulated_scores, 25)),
            "50th": int(np.percentile(simulated_scores, 50)),
            "75th": int(np.percentile(simulated_scores, 75)),
            "90th": int(np.percentile(simulated_scores, 90))
        }
        
        probability_ranges = self._calculate_probability_ranges(simulated_scores)
        
        return TargetSimulationResponse(
            simulated_scores=simulated_scores.tolist()[:100],  # Return first 100 for display
            mean_score=mean_score,
            percentiles=percentiles,
            probability_ranges=probability_ranges
        )
    
    def _run_simulation_batch(self, request: TargetSimulationRequest, batch_size: int) -> List[int]:
        """Run a batch of simulations"""
        scores = []
        
        for _ in range(batch_size):
            score = self._simulate_single_innings(request)
            scores.append(score)
        
        return scores
    
    def _simulate_single_innings(self, request: TargetSimulationRequest) -> int:
        """Simulate a single innings"""
        current_score = request.current_score
        wickets_lost = request.wickets_lost
        overs_remaining = request.overs_remaining
        
        balls_remaining = int(overs_remaining * 6)
        
        # Base run rate influenced by batting/bowling strength
        base_run_rate = 5.0 + (request.batting_strength - request.bowling_strength) * 3
        
        for ball in range(balls_remaining):
            if wickets_lost >= 10:
                break
            
            # Simulate each ball
            ball_outcome = self._simulate_ball(
                base_run_rate,
                wickets_lost,
                balls_remaining - ball,
                request.batting_strength,
                request.bowling_strength
            )
            
            current_score += ball_outcome['runs']
            if ball_outcome['wicket']:
                wickets_lost += 1
        
        return current_score
    
    def _simulate_ball(self, base_run_rate: float, wickets_lost: int, balls_left: int, 
                      batting_strength: float, bowling_strength: float) -> Dict[str, Any]:
        """Simulate outcome of a single ball"""
        
        # Adjust run rate based on match situation
        pressure_factor = self._calculate_pressure_factor(wickets_lost, balls_left)
        adjusted_run_rate = base_run_rate * pressure_factor
        
        # Probability distributions
        dot_ball_prob = 0.3 + (bowling_strength - batting_strength) * 0.2
        single_prob = 0.4
        boundary_prob = 0.08 + batting_strength * 0.1
        six_prob = 0.02 + batting_strength * 0.05
        wicket_prob = 0.02 + (bowling_strength - batting_strength) * 0.02
        
        # Normalize probabilities
        total_prob = dot_ball_prob + single_prob + boundary_prob + six_prob + wicket_prob
        dot_ball_prob /= total_prob
        single_prob /= total_prob
        boundary_prob /= total_prob
        six_prob /= total_prob
        wicket_prob /= total_prob
        
        # Generate random outcome
        rand = random.random()
        
        if rand < wicket_prob:
            return {'runs': 0, 'wicket': True}
        elif rand < wicket_prob + dot_ball_prob:
            return {'runs': 0, 'wicket': False}
        elif rand < wicket_prob + dot_ball_prob + single_prob:
            runs = random.choice([1, 2, 3])
            return {'runs': runs, 'wicket': False}
        elif rand < wicket_prob + dot_ball_prob + single_prob + boundary_prob:
            return {'runs': 4, 'wicket': False}
        else:
            return {'runs': 6, 'wicket': False}
    
    def _calculate_pressure_factor(self, wickets_lost: int, balls_left: int) -> float:
        """Calculate pressure factor affecting run rate"""
        
        # Wicket pressure
        wicket_factor = 1.0 - (wickets_lost / 10) * 0.3
        
        # Time pressure (death overs effect)
        if balls_left <= 36:  # Last 6 overs
            time_factor = 1.2
        elif balls_left <= 60:  # Last 10 overs
            time_factor = 1.1
        else:
            time_factor = 1.0
        
        return wicket_factor * time_factor
    
    def _calculate_probability_ranges(self, scores: np.ndarray) -> Dict[str, float]:
        """Calculate probability of achieving different score ranges"""
        
        ranges = {
            "150+": float(np.mean(scores >= 150)),
            "200+": float(np.mean(scores >= 200)),
            "250+": float(np.mean(scores >= 250)),
            "300+": float(np.mean(scores >= 300)),
            "350+": float(np.mean(scores >= 350))
        }
        
        return ranges