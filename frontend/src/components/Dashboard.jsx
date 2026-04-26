import { useState } from 'react';
import InputForm from './InputForm';
import BurnoutScore from './BurnoutScore';
import Recommendations from './Recommendations';
import SentimentDisplay from './SentimentDisplay';
import { FeatureImportanceChart, BurnoutTrendChart, StressVsSleepChart } from './Charts';
import { predictBurnout, explainPrediction, getBurnoutTrend } from '../services/api';

export default function Dashboard() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [explanation, setExplanation] = useState(null);
  const [trend, setTrend] = useState(null);
  const [error, setError] = useState(null);
  const [lastInput, setLastInput] = useState(null);

  const handlePredict = async (features) => {
    setLoading(true);
    setError(null);
    setLastInput(features);

    try {
      // Run prediction, explanation, and trend in parallel
      const [predResult, explainResult, trendResult] = await Promise.all([
        predictBurnout(features),
        explainPrediction(features).catch(() => null),
        getBurnoutTrend(features).catch(() => null),
      ]);

      setResult(predResult);
      setExplanation(explainResult);
      setTrend(trendResult);
    } catch (err) {
      const msg = err.response?.data?.detail || err.message || 'Prediction failed';
      setError(msg);
      console.error('Prediction error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 py-8">
      {/* Error Banner */}
      {error && (
        <div className="mb-6 p-4 rounded-xl bg-risk-high/10 border border-risk-high/20 animate-fade-in">
          <p className="text-sm text-risk-high">
            ❌ <strong>Error:</strong> {error}
          </p>
        </div>
      )}

      {/* Main Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Column — Input Form */}
        <div className="lg:col-span-4">
          <InputForm onSubmit={handlePredict} loading={loading} />
        </div>

        {/* Right Column — Results */}
        <div className="lg:col-span-8 space-y-6">
          {/* Top Row: Score + Recommendations */}
          {result && (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <BurnoutScore
                score={result.burnout_score}
                riskLevel={result.risk_level}
                engineeredFeatures={result.engineered_features}
              />
              <Recommendations
                suggestions={result.suggestions}
                riskLevel={result.risk_level}
              />
            </div>
          )}

          {/* Sentiment & Anomaly */}
          {result && (result.sentiment || result.anomaly) && (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {result.sentiment && <SentimentDisplay sentiment={result.sentiment} />}
              {result.anomaly && (
                <div className={`glass-card p-5 animate-slide-up ${
                  result.anomaly.is_anomaly ? 'border-risk-medium/30' : ''
                }`}>
                  <h3 className="text-lg font-bold mb-3 gradient-text">Anomaly Detection</h3>
                  <div className="flex items-center gap-3 mb-3">
                    <span className="text-3xl">
                      {result.anomaly.is_anomaly ? '⚠️' : '✅'}
                    </span>
                    <div>
                      <p className={`text-sm font-semibold ${
                        result.anomaly.is_anomaly ? 'text-risk-medium' : 'text-risk-low'
                      }`}>
                        {result.anomaly.is_anomaly ? 'Anomaly Detected' : 'Normal Pattern'}
                      </p>
                      <p className="text-xs text-text-muted mt-1">{result.anomaly.message}</p>
                    </div>
                  </div>
                  <div className="p-3 rounded-xl bg-surface-200">
                    <div className="flex justify-between text-xs">
                      <span className="text-text-muted">Anomaly Score</span>
                      <span className="text-text-secondary font-mono">{result.anomaly.anomaly_score.toFixed(4)}</span>
                    </div>
                    <div className="flex justify-between text-xs mt-2">
                      <span className="text-text-muted">Severity</span>
                      <span className={`font-medium ${
                        result.anomaly.severity === 'high' ? 'text-risk-high' :
                        result.anomaly.severity === 'moderate' ? 'text-risk-medium' : 'text-risk-low'
                      }`}>
                        {result.anomaly.severity.toUpperCase()}
                      </span>
                    </div>
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Charts Row */}
          {explanation && (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <FeatureImportanceChart data={explanation.feature_importance} />
              {trend && (
                <BurnoutTrendChart
                  weeklyScores={trend.weekly_scores}
                  weekLabels={trend.week_labels}
                  trend={trend.trend}
                />
              )}
            </div>
          )}

          {/* Stress vs Sleep Chart */}
          {lastInput && result && (
            <StressVsSleepChart
              stressLevel={lastInput.stress_level}
              sleepHours={lastInput.sleep_hours}
              burnoutScore={result.burnout_score}
            />
          )}

          {/* Empty State */}
          {!result && !loading && (
            <div className="glass-card p-12 text-center animate-fade-in">
              <div className="text-6xl mb-4">🧠</div>
              <h3 className="text-xl font-bold text-text mb-2">Ready to Analyze</h3>
              <p className="text-text-muted text-sm max-w-md mx-auto">
                Adjust the sliders to match your daily habits and click
                <strong className="text-primary"> Predict Burnout Risk</strong> to get
                personalized insights and recommendations.
              </p>
              <div className="mt-6 flex justify-center gap-8 text-xs text-text-muted">
                <span>📊 ML-Powered</span>
                <span>🔍 Explainable AI</span>
                <span>💡 Personalized Tips</span>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Key Factors Banner */}
      {result && result.key_factors && (
        <div className="mt-6 glass-card p-4 animate-slide-up">
          <div className="flex flex-wrap items-center gap-3">
            <span className="text-sm font-semibold text-text-secondary">🔑 Key Factors:</span>
            {result.key_factors.map((factor, i) => (
              <span key={i} className="px-3 py-1 rounded-full bg-primary/10 border border-primary/20 text-xs text-primary font-medium">
                {factor.replace(/_/g, ' ')}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
