import numpy as np
from typing import Dict, Any, List
import random

from app.models.schemas import PlayerAnalysisRequest, PlayerAnalysisResponse

class AnalysisService:
    def __init__(self):
        self.commentary_templates = self._load_commentary_templates()
        self.strategy_rules = self._load_strategy_rules()
    
    async def analyze_player_form(self, request: PlayerAnalysisRequest) -> PlayerAnalysisResponse:
        """Analyze player form and performance trends"""
        
        recent_matches = request.recent_matches
        
        if request.player_type == "batsman":
            form_rating = self._calculate_batting_form(recent_matches)
            strengths, weaknesses = self._analyze_batting_performance(recent_matches)
        else:
            form_rating = self._calculate_bowling_form(recent_matches)
            strengths, weaknesses = self._analyze_bowling_performance(recent_matches)
        
        trend = self._calculate_trend(recent_matches)
        recommendation = self._get_player_recommendation(form_rating, trend, request.player_type)
        
        return PlayerAnalysisResponse(
            form_rating=round(form_rating, 1),
            trend=trend,
            strengths=strengths,
            weaknesses=weaknesses,
            recommendation=recommendation
        )
    
    def _calculate_batting_form(self, matches: List[Dict[str, Any]]) -> float:
        """Calculate batting form rating (0-10)"""
        if not matches:
            return 5.0
        
        scores = [match.get('runs', 0) for match in matches[-5:]]  # Last 5 matches
        strike_rates = [match.get('strike_rate', 100) for match in matches[-5:]]
        
        avg_score = np.mean(scores)
        avg_sr = np.mean(strike_rates)
        
        # Base rating from average
        score_rating = min(10, avg_score / 5)  # 50 runs = 10 rating
        sr_rating = min(10, avg_sr / 10)  # 100 SR = 10 rating
        
        # Consistency bonus
        consistency = 10 - np.std(scores) / 5
        consistency = max(0, min(10, consistency))
        
        form_rating = (score_rating * 0.5 + sr_rating * 0.3 + consistency * 0.2)
        return max(0, min(10, form_rating))
    
    def _calculate_bowling_form(self, matches: List[Dict[str, Any]]) -> float:
        """Calculate bowling form rating (0-10)"""
        if not matches:
            return 5.0
        
        wickets = [match.get('wickets', 0) for match in matches[-5:]]
        economies = [match.get('economy', 6.0) for match in matches[-5:]]
        
        avg_wickets = np.mean(wickets)
        avg_economy = np.mean(economies)
        
        wicket_rating = min(10, avg_wickets * 2.5)  # 4 wickets = 10 rating
        economy_rating = max(0, 10 - (avg_economy - 4))  # 4 economy = 10 rating
        
        form_rating = (wicket_rating * 0.6 + economy_rating * 0.4)
        return max(0, min(10, form_rating))
    
    def _analyze_batting_performance(self, matches: List[Dict[str, Any]]) -> tuple:
        """Analyze batting strengths and weaknesses"""
        strengths = []
        weaknesses = []
        
        if not matches:
            return ["Consistent performer"], ["Limited recent data"]
        
        scores = [match.get('runs', 0) for match in matches[-5:]]
        strike_rates = [match.get('strike_rate', 100) for match in matches[-5:]]
        
        avg_score = np.mean(scores)
        avg_sr = np.mean(strike_rates)
        
        if avg_score > 40:
            strengths.append("High scoring ability")
        if avg_sr > 120:
            strengths.append("Aggressive batting")
        if np.std(scores) < 15:
            strengths.append("Consistent performance")
        
        if avg_score < 20:
            weaknesses.append("Low scoring average")
        if avg_sr < 80:
            weaknesses.append("Slow strike rate")
        if np.std(scores) > 25:
            weaknesses.append("Inconsistent form")
        
        return strengths[:3], weaknesses[:2]
    
    def _analyze_bowling_performance(self, matches: List[Dict[str, Any]]) -> tuple:
        """Analyze bowling strengths and weaknesses"""
        strengths = []
        weaknesses = []
        
        if not matches:
            return ["Experienced bowler"], ["Limited recent data"]
        
        wickets = [match.get('wickets', 0) for match in matches[-5:]]
        economies = [match.get('economy', 6.0) for match in matches[-5:]]
        
        avg_wickets = np.mean(wickets)
        avg_economy = np.mean(economies)
        
        if avg_wickets > 2:
            strengths.append("Wicket-taking ability")
        if avg_economy < 5:
            strengths.append("Economical bowling")
        if np.std(economies) < 1:
            strengths.append("Consistent line and length")
        
        if avg_wickets < 1:
            weaknesses.append("Low wicket count")
        if avg_economy > 7:
            weaknesses.append("Expensive bowling")
        
        return strengths[:3], weaknesses[:2]
    
    def _calculate_trend(self, matches: List[Dict[str, Any]]) -> str:
        """Calculate performance trend"""
        if len(matches) < 3:
            return "Stable"
        
        recent_scores = [match.get('runs', 0) if 'runs' in match else match.get('wickets', 0) 
                        for match in matches[-3:]]
        
        if len(recent_scores) >= 2:
            if recent_scores[-1] > recent_scores[0]:
                return "Improving"
            elif recent_scores[-1] < recent_scores[0]:
                return "Declining"
        
        return "Stable"
    
    def _get_player_recommendation(self, form_rating: float, trend: str, player_type: str) -> str:
        """Get recommendation for player"""
        if form_rating >= 8:
            return f"Excellent form - key {player_type} for team strategy"
        elif form_rating >= 6:
            return f"Good form - reliable {player_type} option"
        elif form_rating >= 4:
            return f"Average form - monitor performance closely"
        else:
            return f"Poor form - consider rotation or support"
    
    async def generate_commentary(self, match_state: Dict[str, Any]) -> str:
        """Generate AI commentary based on match state"""
        
        templates = self.commentary_templates
        
        # Select template based on match situation
        if match_state.get('wickets_lost', 0) >= 7:
            template_type = "pressure"
        elif match_state.get('run_rate', 0) > 8:
            template_type = "aggressive"
        elif match_state.get('overs_completed', 0) > 40:
            template_type = "death_overs"
        else:
            template_type = "general"
        
        template = random.choice(templates.get(template_type, templates["general"]))
        
        # Fill template with match data
        commentary = template.format(
            team=match_state.get('batting_team', 'Team'),
            score=match_state.get('current_score', 0),
            wickets=match_state.get('wickets_lost', 0),
            overs=match_state.get('overs_completed', 0),
            run_rate=match_state.get('run_rate', 0)
        )
        
        return commentary
    
    async def get_strategy_recommendation(self, match_state: Dict[str, Any]) -> Dict[str, Any]:
        """Get strategic recommendations"""
        
        recommendations = {
            "batting": [],
            "bowling": [],
            "fielding": []
        }
        
        wickets_lost = match_state.get('wickets_lost', 0)
        overs_completed = match_state.get('overs_completed', 0)
        run_rate = match_state.get('run_rate', 0)
        
        # Batting recommendations
        if wickets_lost >= 6:
            recommendations["batting"].append("Consolidate and build partnerships")
        elif run_rate < 5:
            recommendations["batting"].append("Increase scoring rate")
        elif overs_completed > 35:
            recommendations["batting"].append("Target boundaries in death overs")
        
        # Bowling recommendations
        if run_rate > 7:
            recommendations["bowling"].append("Vary pace and use yorkers")
        elif wickets_lost < 3:
            recommendations["bowling"].append("Attack with aggressive fields")
        
        # Fielding recommendations
        if overs_completed > 40:
            recommendations["fielding"].append("Bring field up for death overs")
        
        return recommendations
    
    async def get_match_insights(self, match_id: str) -> Dict[str, Any]:
        """Get comprehensive match insights"""
        
        # Mock insights - in real implementation, fetch from database
        insights = {
            "match_id": match_id,
            "key_moments": [
                {"over": 15, "event": "Wicket", "impact": "High"},
                {"over": 32, "event": "Partnership", "impact": "Medium"},
                {"over": 47, "event": "Boundary", "impact": "High"}
            ],
            "performance_summary": {
                "batting_highlights": ["Strong opening partnership", "Middle order collapse"],
                "bowling_highlights": ["Effective powerplay bowling", "Death over struggles"]
            },
            "statistical_summary": {
                "boundaries": 28,
                "sixes": 12,
                "dot_balls": 156,
                "extras": 23
            }
        }
        
        return insights
    
    def _load_commentary_templates(self) -> Dict[str, List[str]]:
        """Load commentary templates"""
        return {
            "general": [
                "{team} are {score}/{wickets} after {overs} overs, run rate at {run_rate:.1f}",
                "Steady progress from {team} as they reach {score} for {wickets}",
                "The scoreboard shows {team} at {score}/{wickets} in {overs} overs"
            ],
            "pressure": [
                "Pressure mounting on {team} with {wickets} wickets down",
                "Critical phase for {team} - need partnerships now",
                "The lower order needs to step up for {team}"
            ],
            "aggressive": [
                "Aggressive batting from {team} - run rate over {run_rate:.1f}",
                "Boundaries flowing freely as {team} accelerate",
                "Momentum firmly with {team} at this stage"
            ],
            "death_overs": [
                "Death overs underway - every run crucial now",
                "Final phase of the innings - time for big hits",
                "Pressure cooker situation in these closing overs"
            ]
        }
    
    def _load_strategy_rules(self) -> Dict[str, Any]:
        """Load strategy recommendation rules"""
        return {
            "powerplay": {
                "batting": ["Attack loose deliveries", "Rotate strike"],
                "bowling": ["Attack with slip fielders", "Bowl tight lines"]
            },
            "middle_overs": {
                "batting": ["Build partnerships", "Rotate strike"],
                "bowling": ["Vary pace", "Use spinners"]
            },
            "death_overs": {
                "batting": ["Target boundaries", "Take calculated risks"],
                "bowling": ["Bowl yorkers", "Use slower balls"]
            }
        }