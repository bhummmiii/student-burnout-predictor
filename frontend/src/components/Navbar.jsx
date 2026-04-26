import { useState, useEffect } from 'react';
import { checkHealth } from '../services/api';

export default function Navbar({ onTrain, training }) {
  const [apiStatus, setApiStatus] = useState('checking');

  useEffect(() => {
    const check = async () => {
      try {
        const data = await checkHealth();
        setApiStatus(data.model_loaded ? 'ready' : 'no_model');
      } catch {
        setApiStatus('offline');
      }
    };
    check();
    const interval = setInterval(check, 15000);
    return () => clearInterval(interval);
  }, []);

  const statusConfig = {
    checking: { color: 'bg-gray-400', text: 'Checking...', pulse: true },
    ready: { color: 'bg-emerald-400', text: 'Model Ready', pulse: false },
    no_model: { color: 'bg-amber-400', text: 'No Model', pulse: true },
    offline: { color: 'bg-red-400', text: 'API Offline', pulse: true },
  };

  const status = statusConfig[apiStatus];

  return (
    <nav className="sticky top-0 z-50 glass-card rounded-none border-x-0 border-t-0">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        {/* Logo & Title */}
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-accent-purple to-accent-blue flex items-center justify-center text-xl">
            🧠
          </div>
          <div>
            <h1 className="text-lg font-bold text-white leading-tight">Burnout Predictor</h1>
            <p className="text-xs text-gray-400">Early Intervention System</p>
          </div>
        </div>

        {/* Actions */}
        <div className="flex items-center gap-4">
          {/* Status indicator */}
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-dark-800/60 border border-white/10">
            <div className={`w-2 h-2 rounded-full ${status.color} ${status.pulse ? 'animate-pulse' : ''}`} />
            <span className="text-xs text-gray-400">{status.text}</span>
          </div>

          {/* Train button */}
          <button
            onClick={onTrain}
            disabled={training || apiStatus === 'offline'}
            className="px-4 py-2 rounded-xl text-sm font-medium border border-white/10 bg-dark-700/40 text-gray-300 hover:bg-dark-600/40 hover:border-accent-purple/30 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
          >
            {training ? (
              <>
                <svg className="animate-spin h-4 w-4" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
                </svg>
                Training...
              </>
            ) : (
              <>⚡ Train Model</>
            )}
          </button>
        </div>
      </div>
    </nav>
  );
}
