// Core cricket data types
export interface MatchState {
  currentScore: number;
  wicketsLost: number;
  oversCompleted: number;
  target?: number;
  inningsType: 'first' | 'second';
  battingTeam: string;
  bowlingTeam: string;
  venue?: string;
  matchPhase: 'powerplay' | 'middle_overs' | 'death_overs';
}

export interface PlayerForm {
  playerName: string;
  recentScores: number[];
  recentStrikeRates: number[];
  matchesPlayed: number;
}

export interface WinProbabilityData {
  winProbability: number;
  confidenceInterval: {
    lower: number;
    upper: number;
  };
  keyFactors: string[];
  recommendation: string;
}

export interface MomentumData {
  momentumIndex: number;
  momentumShift: string;
  pressureIndex: number;
  keyEvents: string[];
}

export interface PartnershipData {
  projectedRuns5Overs: number;
  confidenceRange: {
    lower: number;
    upper: number;
  };
  partnershipRating: string;
  riskFactors: string[];
}

export interface TargetSimulation {
  simulatedScores: number[];
  meanScore: number;
  percentiles: {
    '10th': number;
    '25th': number;
    '50th': number;
    '75th': number;
    '90th': number;
  };
  probabilityRanges: {
    '150+': number;
    '200+': number;
    '250+': number;
    '300+': number;
    '350+': number;
  };
}

export interface PlayerAnalysis {
  formRating: number;
  trend: 'Improving' | 'Declining' | 'Stable';
  strengths: string[];
  weaknesses: string[];
  recommendation: string;
}

// API Request/Response types
export interface WinProbabilityRequest {
  matchInput: MatchState;
  currentBatsmen: string[];
  currentBowler: string;
  runRate: number;
  requiredRunRate?: number;
}

export interface MomentumRequest {
  matchInput: MatchState;
  recentEvents: Array<{
    eventType: string;
    runs?: number;
    player?: string;
    over?: number;
    ball?: number;
  }>;
  last5OversRuns: number[];
}

export interface PartnershipRequest {
  matchInput: MatchState;
  batsman1: PlayerForm;
  batsman2: PlayerForm;
  currentBowler: string;
  partnershipRuns: number;
}

export interface TargetSimulationRequest {
  currentScore: number;
  wicketsLost: number;
  oversRemaining: number;
  battingStrength: number;
  bowlingStrength: number;
}

export interface PlayerAnalysisRequest {
  playerName: string;
  playerType: 'batsman' | 'bowler';
  recentMatches: Array<{
    runs?: number;
    strikeRate?: number;
    wickets?: number;
    economy?: number;
    date: string;
  }>;
}

// UI State types
export interface AppState {
  matchState: MatchState;
  winProbability: WinProbabilityData | null;
  momentum: MomentumData | null;
  partnership: PartnershipData | null;
  targetSimulation: TargetSimulation | null;
  playerAnalysis: PlayerAnalysis | null;
  isLoading: boolean;
  error: string | null;
  darkMode: boolean;
}

// Chart data types
export interface ChartDataPoint {
  over: number;
  winProb: number;
  momentum: number;
  pressure: number;
  runRate: number;
}

export interface MomentumChartData {
  time: string;
  momentum: number;
  pressure: number;
  events: string[];
}

// Team and player data
export interface Team {
  name: string;
  shortName: string;
  color: string;
}

export interface Player {
  name: string;
  team: string;
  type: 'batsman' | 'bowler' | 'all-rounder' | 'wicket-keeper';
  stats: {
    matches: number;
    runs?: number;
    average?: number;
    strikeRate?: number;
    wickets?: number;
    economy?: number;
  };
}

// Commentary and insights
export interface Commentary {
  text: string;
  timestamp: string;
  type: 'general' | 'wicket' | 'boundary' | 'milestone';
}

export interface MatchInsight {
  title: string;
  description: string;
  impact: 'high' | 'medium' | 'low';
  category: 'batting' | 'bowling' | 'fielding' | 'strategy';
}

// Strategy recommendations
export interface StrategyRecommendation {
  batting: string[];
  bowling: string[];
  fielding: string[];
  priority: 'high' | 'medium' | 'low';
}