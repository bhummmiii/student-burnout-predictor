import { useEffect, useState } from 'react';

export default function BurnoutScore({ score, riskLevel, engineeredFeatures }) {
  const [animatedScore, setAnimatedScore] = useState(0);

  // Animate score counter
  useEffect(() => {
    if (score == null) return;
    let start = 0;
    const duration = 1500;
    const increment = score / (duration / 16);
    const timer = setInterval(() => {
      start += increment;
      if (start >= score) {
        setAnimatedScore(score);
        clearInterval(timer);
      } else {
        setAnimatedScore(Math.round(start));
      }
    }, 16);
    return () => clearInterval(timer);
  }, [score]);

  if (score == null) return null;

  // SVG gauge calculations
  const radius = 90;
  const circumference = 2 * Math.PI * radius;
  const progress = (score / 100) * circumference;
  const offset = circumference - progress;

  const riskColors = {
    LOW: { stroke: '#6B9E7D', bg: 'from-risk-low/15 to-risk-low/5', glow: 'risk-glow-low', text: 'text-risk-low' },
    MEDIUM: { stroke: '#C4956A', bg: 'from-risk-medium/15 to-risk-medium/5', glow: 'risk-glow-medium', text: 'text-risk-medium' },
    HIGH: { stroke: '#BF7070', bg: 'from-risk-high/15 to-risk-high/5', glow: 'risk-glow-high', text: 'text-risk-high' },
  };

  const colors = riskColors[riskLevel] || riskColors.MEDIUM;

  return (
    <div className={`glass-card p-6 animate-slide-up ${colors.glow}`}>
      <h2 className="text-xl font-bold mb-4 gradient-text">Burnout Score</h2>

      {/* Circular Gauge */}
      <div className="flex justify-center mb-4">
        <div className="relative">
          <svg width="220" height="220" className="transform -rotate-90">
            {/* Background circle */}
            <circle
              cx="110" cy="110" r={radius}
              fill="none" stroke="rgba(0,0,0,0.06)" strokeWidth="12"
            />
            {/* Progress circle */}
            <circle
              cx="110" cy="110" r={radius}
              fill="none"
              stroke={colors.stroke}
              strokeWidth="12"
              strokeLinecap="round"
              strokeDasharray={circumference}
              strokeDashoffset={offset}
              className="gauge-circle transition-all duration-1000"
            />
          </svg>
          {/* Score text */}
          <div className="absolute inset-0 flex flex-col items-center justify-center">
            <span className={`text-5xl font-extrabold ${colors.text}`}>
              {animatedScore}
            </span>
            <span className="text-sm text-text-muted mt-1">/100</span>
          </div>
        </div>
      </div>

      {/* Risk Badge */}
      <div className="text-center mb-5">
        <span className={`inline-block px-4 py-1.5 rounded-full text-sm font-bold ${
          riskLevel === 'LOW' ? 'bg-risk-low/15 text-risk-low border border-risk-low/25' :
          riskLevel === 'MEDIUM' ? 'bg-risk-medium/15 text-risk-medium border border-risk-medium/25' :
          'bg-risk-high/15 text-risk-high border border-risk-high/25'
        }`}>
          {riskLevel === 'LOW' ? '✅' : riskLevel === 'MEDIUM' ? '⚡' : '🔴'} {riskLevel} RISK
        </span>
      </div>

      {/* Engineered Features */}
      {engineeredFeatures && (
        <div className="space-y-3 border-t border-border pt-4">
          <h3 className="text-xs font-semibold text-text-muted uppercase tracking-wider">Computed Indicators</h3>
          {[
            { label: 'Burnout Index', value: engineeredFeatures.burnout_index, max: 10, color: '#BF7070' },
            { label: 'Sleep Stability', value: engineeredFeatures.sleep_stability, max: 1, color: '#4A6E84' },
            { label: 'Workload Pressure', value: Math.min(engineeredFeatures.workload_pressure, 20), max: 20, color: '#C4956A' },
            { label: 'Engagement Score', value: engineeredFeatures.engagement_score, max: 10, color: '#6B9E7D' },
          ].map(item => (
            <div key={item.label}>
              <div className="flex justify-between text-xs mb-1">
                <span className="text-text-muted">{item.label}</span>
                <span className="text-text-secondary font-medium">{item.value.toFixed(2)}</span>
              </div>
              <div className="h-1.5 bg-surface-200 rounded-full overflow-hidden">
                <div
                  className="h-full rounded-full transition-all duration-1000"
                  style={{
                    width: `${(item.value / item.max) * 100}%`,
                    backgroundColor: item.color,
                  }}
                />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
