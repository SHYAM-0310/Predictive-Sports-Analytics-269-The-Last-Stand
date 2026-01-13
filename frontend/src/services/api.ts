import axios from 'axios';
import {
  WinProbabilityRequest,
  WinProbabilityData,
  MomentumRequest,
  MomentumData,
  PartnershipRequest,
  PartnershipData,
  TargetSimulationRequest,
  TargetSimulation,
  PlayerAnalysisRequest,
  PlayerAnalysis
} from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for logging
api.interceptors.request.use(
  (config) => {
    console.log(`API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('API Request Error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    console.log(`API Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('API Response Error:', error.response?.data || error.message);
    
    if (error.response?.status === 500) {
      throw new Error('Server error. Please try again later.');
    } else if (error.response?.status === 404) {
      throw new Error('API endpoint not found.');
    } else if (error.code === 'ECONNABORTED') {
      throw new Error('Request timeout. Please check your connection.');
    } else {
      throw new Error(error.response?.data?.detail || error.message || 'An error occurred');
    }
  }
);

export class CricketAPI {
  // Win Probability Prediction
  static async predictWinProbability(request: WinProbabilityRequest): Promise<WinProbabilityData> {
    try {
      const response = await api.post('/predict/win', request);
      return response.data;
    } catch (error) {
      console.error('Win probability prediction failed:', error);
      throw error;
    }
  }

  // Momentum Analysis
  static async predictMomentum(request: MomentumRequest): Promise<MomentumData> {
    try {
      const response = await api.post('/predict/momentum', request);
      return response.data;
    } catch (error) {
      console.error('Momentum prediction failed:', error);
      throw error;
    }
  }

  // Partnership Prediction
  static async predictPartnership(request: PartnershipRequest): Promise<PartnershipData> {
    try {
      const response = await api.post('/predict/partnership', request);
      return response.data;
    } catch (error) {
      console.error('Partnership prediction failed:', error);
      throw error;
    }
  }

  // Target Simulation
  static async simulateTarget(request: TargetSimulationRequest): Promise<TargetSimulation> {
    try {
      const response = await api.post('/predict/target', request);
      return response.data;
    } catch (error) {
      console.error('Target simulation failed:', error);
      throw error;
    }
  }

  // Player Analysis
  static async analyzePlayer(request: PlayerAnalysisRequest): Promise<PlayerAnalysis> {
    try {
      const response = await api.post('/analyze/player', request);
      return response.data;
    } catch (error) {
      console.error('Player analysis failed:', error);
      throw error;
    }
  }

  // Generate Commentary
  static async generateCommentary(matchState: any): Promise<{ commentary: string }> {
    try {
      const response = await api.post('/analyze/commentary', matchState);
      return response.data;
    } catch (error) {
      console.error('Commentary generation failed:', error);
      throw error;
    }
  }

  // Get Strategy Recommendations
  static async getStrategyRecommendation(matchState: any): Promise<{ strategy: any }> {
    try {
      const response = await api.post('/analyze/strategy', matchState);
      return response.data;
    } catch (error) {
      console.error('Strategy recommendation failed:', error);
      throw error;
    }
  }

  // Health Check
  static async healthCheck(): Promise<{ status: string; version: string }> {
    try {
      const response = await api.get('/health');
      return response.data;
    } catch (error) {
      console.error('Health check failed:', error);
      throw error;
    }
  }

  // Get Models Status
  static async getModelsStatus(): Promise<any> {
    try {
      const response = await api.get('/predict/models/status');
      return response.data;
    } catch (error) {
      console.error('Models status check failed:', error);
      throw error;
    }
  }
}

// Utility functions for API calls with error handling
export const withErrorHandling = async <T>(
  apiCall: () => Promise<T>,
  errorMessage: string = 'An error occurred'
): Promise<T> => {
  try {
    return await apiCall();
  } catch (error: any) {
    console.error(errorMessage, error);
    throw new Error(error.message || errorMessage);
  }
};

// Mock data for development/testing
export const mockData = {
  winProbability: {
    winProbability: 0.65,
    confidenceInterval: { lower: 0.55, upper: 0.75 },
    keyFactors: ['Strong batting lineup', 'Favorable conditions', 'Good run rate'],
    recommendation: 'Maintain current approach and build partnerships'
  } as WinProbabilityData,

  momentum: {
    momentumIndex: 0.3,
    momentumShift: 'Moderate positive momentum',
    pressureIndex: 0.4,
    keyEvents: ['Boundary in over 15', 'Partnership building', 'Good running between wickets']
  } as MomentumData,

  partnership: {
    projectedRuns5Overs: 42,
    confidenceRange: { lower: 35, upper: 50 },
    partnershipRating: 'Good',
    riskFactors: ['Death overs approaching', 'Required run rate increasing']
  } as PartnershipData,

  targetSimulation: {
    simulatedScores: [280, 295, 310, 275, 320],
    meanScore: 296,
    percentiles: {
      '10th': 250,
      '25th': 275,
      '50th': 295,
      '75th': 315,
      '90th': 340
    },
    probabilityRanges: {
      '150+': 0.95,
      '200+': 0.88,
      '250+': 0.72,
      '300+': 0.45,
      '350+': 0.15
    }
  } as TargetSimulation,

  playerAnalysis: {
    formRating: 7.5,
    trend: 'Improving' as const,
    strengths: ['Consistent scoring', 'Good strike rate', 'Pressure handling'],
    weaknesses: ['Slow starts', 'Spin bowling'],
    recommendation: 'Key player for middle overs - use strategically'
  } as PlayerAnalysis
};

export default api;