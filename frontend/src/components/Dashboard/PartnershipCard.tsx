import React from 'react';
import { usePartnership } from '../../store/useAppStore';
import { Users, TrendingUp } from 'lucide-react';

const PartnershipCard: React.FC = () => {
  const partnership = usePartnership();

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center">
        <Users className="h-5 w-5 mr-2" />
        Partnership Analysis
      </h3>

      {partnership ? (
        <div className="space-y-4">
          <div className="text-center">
            <div className="text-2xl font-bold text-blue-600 dark:text-blue-400">
              {partnership.projectedRuns5Overs}
            </div>
            <div className="text-sm text-gray-600 dark:text-gray-400">
              Projected runs (5 overs)
            </div>
          </div>

          <div className="flex justify-between text-sm">
            <span>Range:</span>
            <span>{partnership.confidenceRange.lower}-{partnership.confidenceRange.upper}</span>
          </div>

          <div className="flex justify-between text-sm">
            <span>Rating:</span>
            <span className="font-medium">{partnership.partnershipRating}</span>
          </div>

          {partnership.riskFactors.length > 0 && (
            <div>
              <div className="text-sm font-medium mb-2">Risk Factors:</div>
              {partnership.riskFactors.map((factor, index) => (
                <div key={index} className="text-xs text-gray-600 dark:text-gray-400">
                  • {factor}
                </div>
              ))}
            </div>
          )}
        </div>
      ) : (
        <div className="text-center py-8 text-gray-500 dark:text-gray-400">
          <TrendingUp className="h-12 w-12 mx-auto mb-3 opacity-50" />
          <p>Run analysis to see partnership data</p>
        </div>
      )}
    </div>
  );
};

export default PartnershipCard;