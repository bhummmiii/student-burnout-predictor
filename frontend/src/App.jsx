import { useState } from 'react';
import Navbar from './components/Navbar';
import Dashboard from './components/Dashboard';
import { trainModels } from './services/api';

export default function App() {
  const [training, setTraining] = useState(false);
  const [trainResult, setTrainResult] = useState(null);

  const handleTrain = async () => {
    setTraining(true);
    setTrainResult(null);
    try {
      const result = await trainModels();
      setTrainResult(result);
      // Auto-dismiss after 6 seconds
      setTimeout(() => setTrainResult(null), 6000);
    } catch (err) {
      setTrainResult({
        status: 'error',
        message: err.response?.data?.detail || 'Training failed. Is the backend running?',
      });
    } finally {
      setTraining(false);
    }
  };

  return (
    <div className="min-h-screen">
      <Navbar onTrain={handleTrain} training={training} />

      {/* Training result banner */}
      {trainResult && (
        <div className={`mx-4 sm:mx-6 mt-4 max-w-7xl lg:mx-auto p-4 rounded-xl animate-slide-up ${
          trainResult.status === 'success'
            ? 'bg-risk-low/10 border border-risk-low/20'
            : 'bg-risk-high/10 border border-risk-high/20'
        }`}>
          <div className="flex items-start justify-between">
            <div>
              <p className={`text-sm font-semibold ${
                trainResult.status === 'success' ? 'text-risk-low' : 'text-risk-high'
              }`}>
                {trainResult.status === 'success' ? '✅ Training Complete' : '❌ Training Failed'}
              </p>
              <p className="text-xs text-text-muted mt-1">{trainResult.message}</p>
              {trainResult.comparison && (
                <div className="flex gap-4 mt-2">
                  {Object.entries(trainResult.comparison).map(([name, metrics]) => (
                    <div key={name} className="text-xs">
                      <span className="text-text-muted">{name}:</span>{' '}
                      <span className={`font-medium ${name === trainResult.best_model ? 'text-risk-low' : 'text-text-secondary'}`}>
                        F1={metrics.f1_score} {name === trainResult.best_model ? '👑' : ''}
                      </span>
                    </div>
                  ))}
                </div>
              )}
            </div>
            <button
              onClick={() => setTrainResult(null)}
              className="text-text-muted hover:text-text-secondary text-lg"
            >
              ✕
            </button>
          </div>
        </div>
      )}

      <Dashboard />

      {/* Footer */}
      <footer className="text-center py-6 text-xs text-text-muted border-t border-border mt-12">
        <p>Student Burnout Prediction & Early Intervention System • Built with FastAPI + React + XGBoost + SHAP</p>
      </footer>
    </div>
  );
}
