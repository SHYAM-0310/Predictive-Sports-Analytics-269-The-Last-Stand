import React from 'react';
import { 
  BarChart3, 
  TrendingUp, 
  Users, 
  Target, 
  User, 
  MessageSquare,
  Settings,
  HelpCircle
} from 'lucide-react';

const Sidebar: React.FC = () => {
  const menuItems = [
    { icon: BarChart3, label: 'Win Probability', active: true },
    { icon: TrendingUp, label: 'Momentum', active: false },
    { icon: Users, label: 'Partnership', active: false },
    { icon: Target, label: 'Target Simulation', active: false },
    { icon: User, label: 'Player Analysis', active: false },
    { icon: MessageSquare, label: 'Commentary', active: false },
  ];

  const bottomItems = [
    { icon: Settings, label: 'Settings' },
    { icon: HelpCircle, label: 'Help' },
  ];

  return (
    <aside className="fixed left-0 top-16 h-[calc(100vh-4rem)] w-64 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700 overflow-y-auto">
      <div className="p-4">
        {/* Navigation Menu */}
        <nav className="space-y-2">
          <div className="text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider mb-3">
            Analytics
          </div>
          
          {menuItems.map((item, index) => (
            <button
              key={index}
              className={`w-full flex items-center space-x-3 px-3 py-2 rounded-lg text-left transition-colors ${
                item.active
                  ? 'bg-blue-50 dark:bg-blue-900/20 text-blue-700 dark:text-blue-300 border border-blue-200 dark:border-blue-800'
                  : 'text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700'
              }`}
            >
              <item.icon className={`h-5 w-5 ${item.active ? 'text-blue-600 dark:text-blue-400' : 'text-gray-500 dark:text-gray-400'}`} />
              <span className="font-medium">{item.label}</span>
            </button>
          ))}
        </nav>

        {/* Quick Stats */}
        <div className="mt-8 p-4 bg-gradient-to-r from-blue-50 to-green-50 dark:from-blue-900/20 dark:to-green-900/20 rounded-lg">
          <h3 className="text-sm font-semibold text-gray-900 dark:text-white mb-2">
            Quick Stats
          </h3>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between">
              <span className="text-gray-600 dark:text-gray-400">Accuracy</span>
              <span className="font-medium text-gray-900 dark:text-white">87%</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-600 dark:text-gray-400">Predictions</span>
              <span className="font-medium text-gray-900 dark:text-white">1,247</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-600 dark:text-gray-400">Uptime</span>
              <span className="font-medium text-green-600 dark:text-green-400">99.9%</span>
            </div>
          </div>
        </div>

        {/* Bottom Menu */}
        <div className="mt-8 pt-4 border-t border-gray-200 dark:border-gray-700">
          <div className="space-y-2">
            {bottomItems.map((item, index) => (
              <button
                key={index}
                className="w-full flex items-center space-x-3 px-3 py-2 rounded-lg text-left text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors"
              >
                <item.icon className="h-5 w-5 text-gray-500 dark:text-gray-400" />
                <span className="font-medium">{item.label}</span>
              </button>
            ))}
          </div>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;