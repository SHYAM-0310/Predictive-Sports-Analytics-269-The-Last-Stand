import React from 'react';
import { MessageSquare, Clock } from 'lucide-react';

const CommentaryPanel: React.FC = () => {
  const mockCommentary = [
    { time: '15:30', text: 'Excellent partnership building between the batsmen', type: 'general' },
    { time: '15:28', text: 'Boundary! Four runs to the cover region', type: 'boundary' },
    { time: '15:25', text: 'Pressure building as required run rate climbs', type: 'general' },
    { time: '15:22', text: 'Strategic timeout called by the fielding team', type: 'general' }
  ];

  return (
    <div className="p-6">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center">
        <MessageSquare className="h-5 w-5 mr-2" />
        Live Commentary
      </h3>

      <div className="space-y-3 max-h-64 overflow-y-auto">
        {mockCommentary.map((comment, index) => (
          <div key={index} className="flex items-start space-x-3 p-3 bg-gray-50 dark:bg-gray-700 rounded-lg">
            <Clock className="h-4 w-4 text-gray-500 mt-0.5 flex-shrink-0" />
            <div className="flex-1">
              <div className="text-xs text-gray-500 dark:text-gray-400 mb-1">
                {comment.time}
              </div>
              <div className="text-sm text-gray-900 dark:text-white">
                {comment.text}
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="mt-4 p-3 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
        <div className="text-sm text-blue-800 dark:text-blue-200">
          💡 AI-powered commentary will appear here during live matches
        </div>
      </div>
    </div>
  );
};

export default CommentaryPanel;