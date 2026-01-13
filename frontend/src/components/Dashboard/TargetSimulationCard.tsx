import React from 'react';
import { useTargetSimulation } from '../../store/useAppStore';
import { Target, BarChart3 } from 'lucide-react';

const TargetSimulationCard: React.FC = () => {
  const targetSimulation = useTargetSimulation();

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center">
        <Target className="h-5 w-5 mr-2" />
        Target Simulation
      </h3>

      {targetSimulation ? (
        <div className="space-y-4">
          <div className="text-center">
            <div className="text-2xl font-bold text-green-600 dark:text-green-400">
              {Math.round(targetSimulation.meanScore)}
            </div>
            <div className="text-sm text-gray-600 dark:text-gray-400">
              Predicted Score
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span>50th percentile:</span>
              <span>{targetSimulation.percentiles['50th']}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span>75th percentile:</span>
              <span>{targetSimulation.percentiles['75th']}</span>
            </div>
            <div className="flex justify-between text-sm">
              <span>90th percentile:</span>
              <span>{targetSimulation.percentiles['90th']}</span>
            </div>
          </div>

          <div>
            <div className="text-sm font-medium mb-2">Score Probabilities:</div>
            <div className="space-y-1">
              <div className="flex justify-between text-xs">
                <span>300+:</span>
                <span>{(targetSimulation.probabilityRanges['300+'] * 100).toFixed(0)}%</span>
              </div>
              <div className="flex justify-between text-xs">
                <span>250+:</span>
                <span>{(targetSimulation.probabilityRanges['250+'] * 100).toFixed(0)}%</span>
              </div>
            </div>
          </div>
        </div>
      ) : (
        <div className="text-center py-8 text-gray-500 dark:text-gray-400">
          <BarChart3 className="h-12 w-12 mx-auto mb-3 opacity-50" />
          <p>Run analysis to see simulation</p>
        </div>
      )}
    </div>
  );
};

export default TargetSimulationCard;