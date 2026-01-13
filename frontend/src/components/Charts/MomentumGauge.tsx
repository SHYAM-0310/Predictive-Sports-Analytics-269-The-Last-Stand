import React from 'react';
import { useMomentum } from '../../store/useAppStore';
import { Activity, ArrowUp, ArrowDown, Minus } from 'lucide-react';

const MomentumGauge: React.FC = () => {
  const momentum = useMomentum();

  const momentumValue = momentum?.momentumIndex || 0;
  const pressureValue = momentum?.pressureIndex || 0;

  // Convert momentum index (-1 to 1) to gauge angle (0 to 180 degrees)
  const getMomentumAngle = (value: number) => {
    return ((value + 1) / 2) * 180;
  };

  // Get color based on momentum value
  const getMomentumColor = (value: number) => {
    if (value > 0.3) return '#22c55e'; // Green
    if (value > 0.1) return '#84cc16'; // Light green
    if (value > -0.1) return '#eab308'; // Yellow
    if (value > -0.3) return '#f97316'; // Orange
    return '#ef4444'; // Red
  };

  // Get momentum direction icon
  const getMomentumIcon = (value: number) => {
    if (value > 0.1) return <ArrowUp className="h-5 w-5 text-green-500" />;
    if (value < -0.1) return <ArrowDown className="h-5 w-5 text-red-500" />;
    return <Minus className="h-5 w-5 text-yellow-500" />;
  };

  const angle = getMomentumAngle(momentumValue);
  const color = getMomentumColor(momentumValue);

  // SVG gauge component
  const GaugeChart = () => {
    const radius = 80;
    const centerX = 100;
    const centerY = 100;
    
    // Create arc path
    const createArcPath = (startAngle: number, endAngle: number, innerRadius: number, outerRadius: number) => {
      const start = polarToCartesian(centerX, centerY, outerRadius, endAngle);
      const end = polarToCartesian(centerX, centerY, outerRadius, startAngle);
      const innerStart = polarToCartesian(centerX, centerY, innerRadius, endAngle);
      const innerEnd = polarToCartesian(centerX, centerY, innerRadius, startAngle);
      
      const largeArcFlag = endAngle - startAngle <= 180 ? "0" : "1";
      
      return [
        "M", start.x, start.y, 
        "A", outerRadius, outerRadius, 0, largeArcFlag, 0, end.x, end.y,
        "L", innerEnd.x, innerEnd.y,
        "A", innerRadius, innerRadius, 0, largeArcFlag, 1, innerStart.x, innerStart.y,
        "Z"
      ].join(" ");
    };

    const polarToCartesian = (centerX: number, centerY: number, radius: number, angleInDegrees: number) => {
      const angleInRadians = (angleInDegrees - 90) * Math.PI / 180.0;
      return {
        x: centerX + (radius * Math.cos(angleInRadians)),
        y: centerY + (radius * Math.sin(angleInRadians))
      };
    };

    // Needle position
    const needleAngle = angle;
    const needleEnd = polarToCartesian(centerX, centerY, radius - 10, needleAngle);

    return (
      <svg width="200" height="120" viewBox="0 0 200 120" className="mx-auto">
        {/* Background arc */}
        <path
          d={createArcPath(0, 180, 60, 80)}
          fill="#e5e7eb"
          className="dark:fill-gray-600"
        />
        
        {/* Colored segments */}
        <path d={createArcPath(0, 36, 60, 80)} fill="#ef4444" />
        <path d={createArcPath(36, 72, 60, 80)} fill="#f97316" />
        <path d={createArcPath(72, 108, 60, 80)} fill="#eab308" />
        <path d={createArcPath(108, 144, 60, 80)} fill="#84cc16" />
        <path d={createArcPath(144, 180, 60, 80)} fill="#22c55e" />
        
        {/* Needle */}
        <line
          x1={centerX}
          y1={centerY}
          x2={needleEnd.x}
          y2={needleEnd.y}
          stroke="#374151"
          strokeWidth="3"
          strokeLinecap="round"
        />
        
        {/* Center circle */}
        <circle
          cx={centerX}
          cy={centerY}
          r="6"
          fill="#374151"
        />
        
        {/* Scale markers */}
        {[-1, -0.5, 0, 0.5, 1].map((value, index) => {
          const markerAngle = getMomentumAngle(value);
          const markerStart = polarToCartesian(centerX, centerY, 85, markerAngle);
          const markerEnd = polarToCartesian(centerX, centerY, 75, markerAngle);
          
          return (
            <g key={index}>
              <line
                x1={markerStart.x}
                y1={markerStart.y}
                x2={markerEnd.x}
                y2={markerEnd.y}
                stroke="#6b7280"
                strokeWidth="2"
              />
              <text
                x={polarToCartesian(centerX, centerY, 95, markerAngle).x}
                y={polarToCartesian(centerX, centerY, 95, markerAngle).y}
                textAnchor="middle"
                dominantBaseline="middle"
                fontSize="10"
                fill="#6b7280"
              >
                {value}
              </text>
            </g>
          );
        })}
      </svg>
    );
  };

  return (
    <div className="space-y-4">
      {/* Momentum Value Display */}
      <div className="text-center">
        <div className="flex items-center justify-center space-x-2 mb-2">
          {getMomentumIcon(momentumValue)}
          <span className="text-2xl font-bold" style={{ color }}>
            {momentumValue.toFixed(2)}
          </span>
        </div>
        <div className="text-sm text-gray-600 dark:text-gray-400">
          {momentum?.momentumShift || 'Neutral momentum'}
        </div>
      </div>

      {/* Gauge Chart */}
      <div className="flex justify-center">
        <GaugeChart />
      </div>

      {/* Momentum Details */}
      {momentum && (
        <div className="space-y-3">
          <div className="grid grid-cols-2 gap-4">
            <div className="text-center p-3 bg-gray-50 dark:bg-gray-700 rounded-lg">
              <div className="text-lg font-semibold text-gray-900 dark:text-white">
                {(pressureValue * 100).toFixed(0)}%
              </div>
              <div className="text-xs text-gray-600 dark:text-gray-400">
                Pressure Index
              </div>
            </div>
            
            <div className="text-center p-3 bg-gray-50 dark:bg-gray-700 rounded-lg">
              <div className="text-lg font-semibold text-gray-900 dark:text-white">
                {momentum.keyEvents.length}
              </div>
              <div className="text-xs text-gray-600 dark:text-gray-400">
                Key Events
              </div>
            </div>
          </div>

          {/* Key Events */}
          {momentum.keyEvents.length > 0 && (
            <div>
              <h4 className="text-sm font-semibold text-gray-900 dark:text-white mb-2">
                Recent Events
              </h4>
              <div className="space-y-1">
                {momentum.keyEvents.map((event, index) => (
                  <div key={index} className="flex items-center space-x-2">
                    <Activity className="h-3 w-3 text-blue-500" />
                    <span className="text-sm text-gray-700 dark:text-gray-300">
                      {event}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* No Data State */}
      {!momentum && (
        <div className="text-center py-8 text-gray-500 dark:text-gray-400">
          <Activity className="h-12 w-12 mx-auto mb-3 opacity-50" />
          <p>Run analysis to see momentum</p>
        </div>
      )}
    </div>
  );
};

export default MomentumGauge;