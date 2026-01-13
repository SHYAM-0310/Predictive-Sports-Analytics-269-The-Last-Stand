import React from 'react';
import MatchInputForm from '../Forms/MatchInputForm';
import WinProbabilityChart from '../Charts/WinProbabilityChart';
import MomentumGauge from '../Charts/MomentumGauge';
import PressureIndicator from '../Charts/PressureIndicator';
import PartnershipCard from './PartnershipCard';
import TargetSimulationCard from './TargetSimulationCard';
import PlayerAnalysisCard from './PlayerAnalysisCard';
import CommentaryPanel from './CommentaryPanel';
import { useAppStore } from '../../store/useAppStore';

const Dashboard: React.FC = () => {
  const { winProbability, momentum, partnership, targetSimulation, playerAnalysis, isLoading } = useAppStore();

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
        <h2 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">
          Cricket Analytics Dashboard
        </h2>
        <p className="text-gray-600 dark:text-gray-400">
          Real-time AI-powered cricket match analysis and predictions
        </p>
      </div>

      {/* Match Input */}
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700">
        <MatchInputForm />
      </div>

      {/* Main Analytics Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Win Probability */}
        <div className="lg:col-span-2">
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700 h-full">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
              Win Probability
            </h3>
            <WinProbabilityChart />
          </div>
        </div>

        {/* Momentum & Pressure */}
        <div className="space-y-6">
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
              Momentum
            </h3>
            <MomentumGauge />
          </div>

          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
              Pressure Index
            </h3>
            <PressureIndicator />
          </div>
        </div>
      </div>

      {/* Secondary Analytics Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6">
        <PartnershipCard />
        <TargetSimulationCard />
        <PlayerAnalysisCard />
      </div>

      {/* Commentary Panel */}
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700">
        <CommentaryPanel />
      </div>

      {/* Loading Overlay */}
      {isLoading && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white dark:bg-gray-800 rounded-lg p-6 flex items-center space-x-4">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
            <span className="text-gray-900 dark:text-white font-medium">
              Analyzing match data...
            </span>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;