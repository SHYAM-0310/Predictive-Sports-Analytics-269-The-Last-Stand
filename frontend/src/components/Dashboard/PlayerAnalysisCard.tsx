import React from 'react';
import { usePlayerAnalysis } from '../../store/useAppStore';
import { User, Star } from 'lucide-react';

const PlayerAnalysisCard: React.FC = () => {
  const playerAnalysis = usePlayerAnalysis();

  const getFormColor = (rating: number) => {
    if (rating >= 8) return 'text-green-600 dark:text-green-400';
    if (rating >= 6) return 'text-yellow-600 dark:text-yellow-400';
    return 'text-red-600 dark:text-red-400';
  };

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center">
        <User className="h-5 w-5 mr-2" />
        Player Analysis
      </h3>

      {playerAnalysis ? (
        <div className="space-y-4">
          <div className="text-center">
            <div className={`text-2xl font-bold ${getFormColor(playerAnalysis.formRating)}`}>
              {playerAnalysis.formRating.toFixed(1)}
            </div>
            <div className="text-sm text-gray-600 dark:text-gray-400">
              Form Rating
            </div>
          </div>

          <div className="flex justify-between text-sm">
            <span>Trend:</span>
            <span className="font-medium">{playerAnalysis.trend}</span>
          </div>

          {playerAnalysis.strengths.length > 0 && (
            <div>
              <div className="text-sm font-medium mb-2 flex items-center">
                <Star className="h-4 w-4 mr-1" />
                Strengths:
              </div>
              {playerAnalysis.strengths.slice(0, 2).map((strength, index) => (
                <div key={index} className="text-xs text-green-600 dark:text-green-400">
                  • {strength}
                </div>
              ))}
            </div>
          )}

          <div className="text-xs text-gray-600 dark:text-gray-400 bg-gray-50 dark:bg-gray-700 p-2 rounded">
            {playerAnalysis.recommendation}
          </div>
        </div>
      ) : (
        <div className="text-center py-8 text-gray-500 dark:text-gray-400">
          <User className="h-12 w-12 mx-auto mb-3 opacity-50" />
          <p>Run analysis to see player data</p>
        </div>
      )}
    </div>
  );
};

export default PlayerAnalysisCard;