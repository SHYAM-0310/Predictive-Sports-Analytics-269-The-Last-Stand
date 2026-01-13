from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import logging

from app.models.schemas import PlayerAnalysisRequest, PlayerAnalysisResponse
from app.services.analysis_service import AnalysisService

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/player", response_model=PlayerAnalysisResponse)
async def analyze_player(request: PlayerAnalysisRequest):
    """Analyze player form and performance"""
    try:
        service = AnalysisService()
        result = await service.analyze_player_form(request)
        return result
    except Exception as e:
        logger.error(f"Player analysis error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Player analysis failed: {str(e)}")

@router.post("/commentary")
async def generate_commentary(match_state: Dict[str, Any]):
    """Generate AI commentary for current match state"""
    try:
        service = AnalysisService()
        commentary = await service.generate_commentary(match_state)
        return {"commentary": commentary}
    except Exception as e:
        logger.error(f"Commentary generation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Commentary generation failed: {str(e)}")

@router.post("/strategy")
async def get_strategy_recommendation(match_state: Dict[str, Any]):
    """Get strategic recommendations based on match state"""
    try:
        service = AnalysisService()
        strategy = await service.get_strategy_recommendation(match_state)
        return {"strategy": strategy}
    except Exception as e:
        logger.error(f"Strategy recommendation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Strategy recommendation failed: {str(e)}")

@router.get("/insights/{match_id}")
async def get_match_insights(match_id: str):
    """Get comprehensive match insights and analytics"""
    try:
        service = AnalysisService()
        insights = await service.get_match_insights(match_id)
        return insights
    except Exception as e:
        logger.error(f"Match insights error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get match insights: {str(e)}")