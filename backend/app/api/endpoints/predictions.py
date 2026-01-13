from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any
import logging

from app.models.schemas import (
    WinProbabilityRequest, WinProbabilityResponse,
    MomentumRequest, MomentumResponse,
    PartnershipRequest, PartnershipResponse,
    TargetSimulationRequest, TargetSimulationResponse
)
from app.services.prediction_service import PredictionService
from app.services.simulation_service import SimulationService

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/win", response_model=WinProbabilityResponse)
async def predict_win_probability(request: WinProbabilityRequest):
    """Predict win probability based on current match state"""
    try:
        service = PredictionService()
        result = await service.predict_win_probability(request)
        return result
    except Exception as e:
        logger.error(f"Win probability prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@router.post("/momentum", response_model=MomentumResponse)
async def predict_momentum(request: MomentumRequest):
    """Analyze momentum shift and pressure index"""
    try:
        service = PredictionService()
        result = await service.predict_momentum(request)
        return result
    except Exception as e:
        logger.error(f"Momentum prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Momentum analysis failed: {str(e)}")

@router.post("/partnership", response_model=PartnershipResponse)
async def predict_partnership(request: PartnershipRequest):
    """Predict partnership performance for next 5 overs"""
    try:
        service = PredictionService()
        result = await service.predict_partnership(request)
        return result
    except Exception as e:
        logger.error(f"Partnership prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Partnership prediction failed: {str(e)}")

@router.post("/target", response_model=TargetSimulationResponse)
async def simulate_target(request: TargetSimulationRequest):
    """Run Monte Carlo simulation for target prediction"""
    try:
        service = SimulationService()
        result = await service.simulate_target(request)
        return result
    except Exception as e:
        logger.error(f"Target simulation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Target simulation failed: {str(e)}")

@router.get("/models/status")
async def get_models_status():
    """Get status of all ML models"""
    try:
        service = PredictionService()
        status = await service.get_models_status()
        return status
    except Exception as e:
        logger.error(f"Model status error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get model status: {str(e)}")