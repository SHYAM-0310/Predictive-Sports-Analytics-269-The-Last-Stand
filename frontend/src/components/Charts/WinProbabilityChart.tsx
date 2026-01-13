import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Area, AreaChart } from 'recharts';
import { useWinProbability } from '../../store/useAppStore';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

const WinProbabilityChart: React.FC = () => {
  const winProbability = useWinProbability();

  // Generate sample data for the chart (in real app, this would come from historical data)
  const generateChartData = () => {
    const data = [];
    const currentProb = winProbability?.winProbability || 0.5;
    
    for (let i = 0; i <= 50; i++) {
      // Simulate probability changes over overs
      let prob = 0.5;
      if (i < 10) {
        prob = 0.5 + (Math.random() - 0.5) * 0.2;
      } else if (i < 40) {
        prob = 0.5 + (Math.random() - 0.5) * 0.3;
      } else {
        prob = currentProb + (Math.random() - 0.5) * 0.1;
      }
      
      data.push({
        over: i,
        winProb: Math.max(0, Math.min(1, prob)),
        confidence: Math.max(0, Math.min(1, prob + (Math.random() - 0.5) * 0.1))
      });
    }
    
    return data;
  };

  const chartData = generateChartData();
  const currentWinProb = winProbability?.winProbability || 0;

  const getProbabilityColor = (prob: number) => {
    if (prob >= 0.7) return '#22c55e'; // Green
    if (prob >= 0.5) return '#eab308'; // Yellow
    if (prob >= 0.3) return '#f97316'; // Orange
    return '#ef4444'; // Red
  };

  const getProbabilityIcon = (prob: number) => {
    if (prob >= 0.6) return <TrendingUp className="h-5 w-5 text-green-500" />;
    if (prob >= 0.4) return <Minus className="h-5 w-5 text-yellow-500" />;
    return <TrendingDown className="h-5 w-5 text-red-500" />;
  };

  const CustomTooltip = ({ active, payload, label }: any) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-white dark:bg-gray-800 p-3 border border-gray-200 dark:border-gray-600 rounded-lg shadow-lg">
          <p className="text-sm font-medium text-gray-900 dark:text-white">
            Over {label}
          </p>
          <p className="text-sm text-blue-600 dark:text-blue-400">
            Win Probability: {(payload[0].value * 100).toFixed(1)}%
          </p>
        </div>
      );
    }
    return null;
  };

  return (
    <div className="space-y-4">
      {/* Current Win Probability Display */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-3">
          {getProbabilityIcon(currentWinProb)}
          <div>
            <div className="text-3xl font-bold" style={{ color: getProbabilityColor(currentWinProb) }}>
              {(currentWinProb * 100).toFixed(1)}%
            </div>
            <div className="text-sm text-gray-600 dark:text-gray-400">
              Win Probability
            </div>
          </div>
        </div>

        {winProbability && (
          <div className="text-right">
            <div className="text-sm text-gray-600 dark:text-gray-400">
              Confidence Range
            </div>
            <div className="text-lg font-semibold text-gray-900 dark:text-white">
              {(winProbability.confidenceInterval.lower * 100).toFixed(1)}% - {(winProbability.confidenceInterval.upper * 100).toFixed(1)}%
            </div>
          </div>
        )}
      </div>

      {/* Win Probability Chart */}
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="winProbGradient" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3}/>
                <stop offset="95%" stopColor="#3b82f6" stopOpacity={0}/>
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" opacity={0.3} />
            <XAxis 
              dataKey="over" 
              stroke="#6b7280"
              fontSize={12}
              tickLine={false}
            />
            <YAxis 
              domain={[0, 1]}
              tickFormatter={(value) => `${(value * 100).toFixed(0)}%`}
              stroke="#6b7280"
              fontSize={12}
              tickLine={false}
            />
            <Tooltip content={<CustomTooltip />} />
            <Area
              type="monotone"
              dataKey="winProb"
              stroke="#3b82f6"
              strokeWidth={2}
              fill="url(#winProbGradient)"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Key Factors */}
      {winProbability && (
        <div className="space-y-3">
          <h4 className="text-sm font-semibold text-gray-900 dark:text-white">
            Key Factors
          </h4>
          <div className="space-y-2">
            {winProbability.keyFactors.map((factor, index) => (
              <div key={index} className="flex items-center space-x-2">
                <div className="w-2 h-2 bg-blue-500 rounded-full" />
                <span className="text-sm text-gray-700 dark:text-gray-300">
                  {factor}
                </span>
              </div>
            ))}
          </div>
          
          <div className="mt-4 p-3 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
            <h5 className="text-sm font-medium text-blue-900 dark:text-blue-300 mb-1">
              Recommendation
            </h5>
            <p className="text-sm text-blue-800 dark:text-blue-200">
              {winProbability.recommendation}
            </p>
          </div>
        </div>
      )}

      {/* No Data State */}
      {!winProbability && (
        <div className="h-64 flex items-center justify-center text-gray-500 dark:text-gray-400">
          <div className="text-center">
            <TrendingUp className="h-12 w-12 mx-auto mb-3 opacity-50" />
            <p>Run analysis to see win probability</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default WinProbabilityChart;