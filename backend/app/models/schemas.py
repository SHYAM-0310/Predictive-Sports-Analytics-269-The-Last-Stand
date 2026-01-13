from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum

class MatchPhase(str, Enum):
    POWERPLAY = "powerplay"
    MIDDLE_OVERS = "middle_overs"
    DEATH_OVERS = "death_overs"

class InningsType(str, Enum):
    FIRST = "first"
    SECOND = "second"

class MatchInput(BaseModel):
    current_score: int = Field(..., ge=0)
    wickets_lost: int = Field(..., ge=0, le=10)
    overs_completed: float = Field(..., ge=0, le=50)
    target: Optional[int] = Field(None, ge=0)
    innings_type: InningsType
    batting_team: str
    bowling_team: str
    venue: Optional[str] = None
    match_phase: MatchPhase

class PlayerForm(BaseModel):
    player_name: str
    recent_scores: List[int]
    recent_strike_rates: List[float]
    matches_played: int

class WinProbabilityRequest(BaseModel):
    match_input: MatchInput
    current_batsmen: List[str]
    current_bowler: str
    run_rate: float
    required_run_rate: Optional[float] = None

class WinProbabilityResponse(BaseModel):
    win_probability: float = Field(..., ge=0, le=1)
    confidence_interval: Dict[str, float]
    key_factors: List[str]
    recommendation: str

class MomentumRequest(BaseModel):
    match_input: MatchInput
    recent_events: List[Dict[str, Any]]
    last_5_overs_runs: List[int]

class MomentumResponse(BaseModel):
    momentum_index: float = Field(..., ge=-1, le=1)
    momentum_shift: str
    pressure_index: float = Field(..., ge=0, le=1)
    key_events: List[str]

class PartnershipRequest(BaseModel):
    match_input: MatchInput
    batsman1: PlayerForm
    batsman2: PlayerForm
    current_bowler: str
    partnership_runs: int

class PartnershipResponse(BaseModel):
    projected_runs_5_overs: int
    confidence_range: Dict[str, int]
    partnership_rating: str
    risk_factors: List[str]

class TargetSimulationRequest(BaseModel):
    current_score: int
    wickets_lost: int
    overs_remaining: float
    batting_strength: float = Field(..., ge=0, le=1)
    bowling_strength: float = Field(..., ge=0, le=1)

class TargetSimulationResponse(BaseModel):
    simulated_scores: List[int]
    mean_score: float
    percentiles: Dict[str, int]
    probability_ranges: Dict[str, float]

class PlayerAnalysisRequest(BaseModel):
    player_name: str
    player_type: str  # "batsman" or "bowler"
    recent_matches: List[Dict[str, Any]]

class PlayerAnalysisResponse(BaseModel):
    form_rating: float = Field(..., ge=0, le=10)
    trend: str
    strengths: List[str]
    weaknesses: List[str]
    recommendation: str