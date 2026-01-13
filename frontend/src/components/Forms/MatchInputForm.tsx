import React, { useState } from 'react';
import { useAppStore } from '../../store/useAppStore';
import { CricketAPI, mockData } from '../../services/api';
import { Play, RotateCcw } from 'lucide-react';

const MatchInputForm: React.FC = () => {
  const { 
    matchState, 
    setMatchState, 
    setWinProbability, 
    setMomentum, 
    setPartnership,
    setTargetSimulation,
    setLoading, 
    setError,
    error 
  } = useAppStore();

  const [currentBatsmen, setCurrentBatsmen] = useState(['Virat Kohli', 'Rohit Sharma']);
  const [currentBowler, setCurrentBowler] = useState('Jasprit Bumrah');

  const handleInputChange = (field: string, value: any) => {
    setMatchState({ [field]: value });
  };

  const calculateRunRate = () => {
    if (matchState.oversCompleted === 0) return 0;
    return matchState.currentScore / matchState.oversCompleted;
  };

  const calculateRequiredRunRate = () => {
    if (matchState.inningsType === 'first' || !matchState.target) return 0;
    const runsNeeded = matchState.target - matchState.currentScore;
    const oversLeft = 50 - matchState.oversCompleted;
    return oversLeft > 0 ? runsNeeded / oversLeft : 0;
  };

  const runPredictions = async () => {
    setLoading(true);
    setError(null);

    try {
      const runRate = calculateRunRate();
      const requiredRunRate = calculateRequiredRunRate();

      // Use mock data if API is not available
      if (error?.includes('API connection failed')) {
        // Simulate API delay
        await new Promise(resolve => setTimeout(resolve, 1500));
        
        setWinProbability(mockData.winProbability);
        setMomentum(mockData.momentum);
        setPartnership(mockData.partnership);
        setTargetSimulation(mockData.targetSimulation);
      } else {
        // Real API calls
        const winProbRequest = {
          matchInput: matchState,
          currentBatsmen,
          currentBowler,
          runRate,
          requiredRunRate: matchState.inningsType === 'second' ? requiredRunRate : undefined
        };

        const momentumRequest = {
          matchInput: matchState,
          recentEvents: [
            { eventType: 'boundary', runs: 4, over: Math.floor(matchState.oversCompleted) },
            { eventType: 'single', runs: 1, over: Math.floor(matchState.oversCompleted) },
            { eventType: 'dot_ball', runs: 0, over: Math.floor(matchState.oversCompleted) }
          ],
          last5OversRuns: [8, 12, 6, 15, 9]
        };

        const partnershipRequest = {
          matchInput: matchState,
          batsman1: {
            playerName: currentBatsmen[0],
            recentScores: [45, 23, 67, 12, 89],
            recentStrikeRates: [120, 95, 145, 80, 160],
            matchesPlayed: 50
          },
          batsman2: {
            playerName: currentBatsmen[1],
            recentScores: [34, 56, 23, 78, 45],
            recentStrikeRates: [110, 125, 90, 140, 115],
            matchesPlayed: 45
          },
          currentBowler,
          partnershipRuns: 25
        };

        const targetSimRequest = {
          currentScore: matchState.currentScore,
          wicketsLost: matchState.wicketsLost,
          oversRemaining: 50 - matchState.oversCompleted,
          battingStrength: 0.7,
          bowlingStrength: 0.6
        };

        // Run predictions in parallel
        const [winProb, momentum, partnership, targetSim] = await Promise.all([
          CricketAPI.predictWinProbability(winProbRequest),
          CricketAPI.predictMomentum(momentumRequest),
          CricketAPI.predictPartnership(partnershipRequest),
          CricketAPI.simulateTarget(targetSimRequest)
        ]);

        setWinProbability(winProb);
        setMomentum(momentum);
        setPartnership(partnership);
        setTargetSimulation(targetSim);
      }
    } catch (err: any) {
      console.error('Prediction error:', err);
      setError(err.message || 'Failed to run predictions');
    } finally {
      setLoading(false);
    }
  };

  const resetForm = () => {
    setMatchState({
      currentScore: 0,
      wicketsLost: 0,
      oversCompleted: 0,
      target: undefined,
      inningsType: 'first',
      battingTeam: 'Team A',
      bowlingTeam: 'Team B',
      matchPhase: 'powerplay'
    });
    setCurrentBatsmen(['Virat Kohli', 'Rohit Sharma']);
    setCurrentBowler('Jasprit Bumrah');
  };

  return (
    <div className="p-6">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-6">
        Match Input
      </h3>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
        {/* Basic Match Info */}
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Current Score
          </label>
          <input
            type="number"
            value={matchState.currentScore}
            onChange={(e) => handleInputChange('currentScore', parseInt(e.target.value) || 0)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
            min="0"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Wickets Lost
          </label>
          <input
            type="number"
            value={matchState.wicketsLost}
            onChange={(e) => handleInputChange('wicketsLost', parseInt(e.target.value) || 0)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
            min="0"
            max="10"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Overs Completed
          </label>
          <input
            type="number"
            step="0.1"
            value={matchState.oversCompleted}
            onChange={(e) => handleInputChange('oversCompleted', parseFloat(e.target.value) || 0)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
            min="0"
            max="50"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Innings Type
          </label>
          <select
            value={matchState.inningsType}
            onChange={(e) => handleInputChange('inningsType', e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
          >
            <option value="first">First Innings</option>
            <option value="second">Second Innings</option>
          </select>
        </div>

        {/* Team Info */}
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Batting Team
          </label>
          <input
            type="text"
            value={matchState.battingTeam}
            onChange={(e) => handleInputChange('battingTeam', e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Bowling Team
          </label>
          <input
            type="text"
            value={matchState.bowlingTeam}
            onChange={(e) => handleInputChange('bowlingTeam', e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
          />
        </div>

        {/* Target (for second innings) */}
        {matchState.inningsType === 'second' && (
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Target
            </label>
            <input
              type="number"
              value={matchState.target || ''}
              onChange={(e) => handleInputChange('target', parseInt(e.target.value) || undefined)}
              className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
              min="1"
            />
          </div>
        )}

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Match Phase
          </label>
          <select
            value={matchState.matchPhase}
            onChange={(e) => handleInputChange('matchPhase', e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 dark:bg-gray-700 dark:text-white"
          >
            <option value="powerplay">Powerplay (1-10)</option>
            <option value="middle_overs">Middle Overs (11-40)</option>
            <option value="death_overs">Death Overs (41-50)</option>
          </select>
        </div>
      </div>

      {/* Current Stats Display */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6 p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
        <div className="text-center">
          <div className="text-2xl font-bold text-blue-600 dark:text-blue-400">
            {calculateRunRate().toFixed(1)}
          </div>
          <div className="text-sm text-gray-600 dark:text-gray-400">Run Rate</div>
        </div>
        
        {matchState.inningsType === 'second' && (
          <div className="text-center">
            <div className="text-2xl font-bold text-orange-600 dark:text-orange-400">
              {calculateRequiredRunRate().toFixed(1)}
            </div>
            <div className="text-sm text-gray-600 dark:text-gray-400">Required RR</div>
          </div>
        )}
        
        <div className="text-center">
          <div className="text-2xl font-bold text-green-600 dark:text-green-400">
            {10 - matchState.wicketsLost}
          </div>
          <div className="text-sm text-gray-600 dark:text-gray-400">Wickets Left</div>
        </div>
        
        <div className="text-center">
          <div className="text-2xl font-bold text-purple-600 dark:text-purple-400">
            {(50 - matchState.oversCompleted).toFixed(1)}
          </div>
          <div className="text-sm text-gray-600 dark:text-gray-400">Overs Left</div>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex space-x-4">
        <button
          onClick={runPredictions}
          className="flex items-center space-x-2 px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium transition-colors"
        >
          <Play className="h-5 w-5" />
          <span>Run Analysis</span>
        </button>

        <button
          onClick={resetForm}
          className="flex items-center space-x-2 px-6 py-3 bg-gray-600 hover:bg-gray-700 text-white rounded-lg font-medium transition-colors"
        >
          <RotateCcw className="h-5 w-5" />
          <span>Reset</span>
        </button>
      </div>
    </div>
  );
};

export default MatchInputForm;