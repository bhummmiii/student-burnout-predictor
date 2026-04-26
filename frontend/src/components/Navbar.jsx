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
    checking: { color: 'bg-text-muted', text: 'Checking...', pulse: true },
    ready: { color: 'bg-risk-low', text: 'Model Ready', pulse: false },
    no_model: { color: 'bg-risk-medium', text: 'No Model', pulse: true },
    offline: { color: 'bg-risk-high', text: 'API Offline', pulse: true },
  };

  const status = statusConfig[apiStatus];

  return (
    <nav className="sticky top-0 z-50 glass-card rounded-none border-x-0 border-t-0">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        {/* Logo & Title */}
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-primary flex items-center justify-center text-xl">
            🧠
          </div>
          <div>
            <h1 className="text-lg font-bold text-text leading-tight">Burnout Predictor</h1>
            <p className="text-xs text-text-muted">Early Intervention System</p>
          </div>
        </div>

        {/* Actions */}
        <div className="flex items-center gap-4">
          {/* Status indicator */}
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-surface-200 border border-border">
            <div className={`w-2 h-2 rounded-full ${status.color} ${status.pulse ? 'animate-pulse' : ''}`} />
            <span className="text-xs text-text-muted">{status.text}</span>
          </div>

          {/* Train button */}
          <button
            onClick={onTrain}
            disabled={training || apiStatus === 'offline'}
            className="px-4 py-2 rounded-xl text-sm font-medium border border-border bg-surface-200 text-text-secondary hover:bg-surface-300 hover:border-primary/30 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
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
