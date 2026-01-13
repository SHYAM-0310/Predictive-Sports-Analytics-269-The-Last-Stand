import React from 'react';
import { useMomentum } from '../../store/useAppStore';
import { Gauge } from 'lucide-react';

const PressureIndicator: React.FC = () => {
  const momentum = useMomentum();
  const pressureValue = momentum?.pressureIndex || 0;

  const getPressureColor = (value: number) => {
    if (value >= 0.8) return '#ef4444';
    if (value >= 0.6) return '#f97316';
    if (value >= 0.4) return '#eab308';
    if (value >= 0.2) return '#84cc16';
    return '#22c55e';
  };

  const getPressureLabel = (value: number) => {
    if (value >= 0.8) return 'Extreme';
    if (value >= 0.6) return 'High';
    if (value >= 0.4) return 'Medium';
    if (value >= 0.2) return 'Low';
    return 'Minimal';
  };

  return (
    <div className="space-y-4">
      <div className="text-center">
        <div className="text-3xl font-bold mb-2" style={{ color: getPressureColor(pressureValue) }}>
          {(pressureValue * 100).toFixed(0)}%
        </div>
        <div className="text-sm text-gray-600 dark:text-gray-400">
          {getPressureLabel(pressureValue)} Pressure
        </div>
      </div>

      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-4">
        <div
          className="h-4 rounded-full transition-all duration-500"
          style={{
            width: `${pressureValue * 100}%`,
            backgroundColor: getPressureColor(pressureValue)
          }}
        />
      </div>

      {!momentum && (
        <div className="text-center py-8 text-gray-500 dark:text-gray-400">
          <Gauge className="h-12 w-12 mx-auto mb-3 opacity-50" />
          <p>Run analysis to see pressure</p>
        </div>
      )}
    </div>
  );
};

export default PressureIndicator;