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
    LOW: { stroke: '#10b981', bg: 'from-emerald-500/20 to-emerald-600/5', glow: 'risk-glow-low', text: 'text-emerald-400' },
    MEDIUM: { stroke: '#f59e0b', bg: 'from-amber-500/20 to-amber-600/5', glow: 'risk-glow-medium', text: 'text-amber-400' },
    HIGH: { stroke: '#ef4444', bg: 'from-red-500/20 to-red-600/5', glow: 'risk-glow-high', text: 'text-red-400' },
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
              fill="none" stroke="rgba(255,255,255,0.05)" strokeWidth="12"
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
            <span className="text-sm text-gray-400 mt-1">/100</span>
          </div>
        </div>
      </div>

      {/* Risk Badge */}
      <div className="text-center mb-5">
        <span className={`inline-block px-4 py-1.5 rounded-full text-sm font-bold ${
          riskLevel === 'LOW' ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30' :
          riskLevel === 'MEDIUM' ? 'bg-amber-500/20 text-amber-400 border border-amber-500/30' :
          'bg-red-500/20 text-red-400 border border-red-500/30'
        }`}>
          {riskLevel === 'LOW' ? '✅' : riskLevel === 'MEDIUM' ? '⚡' : '🔴'} {riskLevel} RISK
        </span>
      </div>

      {/* Engineered Features */}
      {engineeredFeatures && (
        <div className="space-y-3 border-t border-white/10 pt-4">
          <h3 className="text-xs font-semibold text-gray-400 uppercase tracking-wider">Computed Indicators</h3>
          {[
            { label: 'Burnout Index', value: engineeredFeatures.burnout_index, max: 10, color: '#ef4444' },
            { label: 'Sleep Stability', value: engineeredFeatures.sleep_stability, max: 1, color: '#6366f1' },
            { label: 'Workload Pressure', value: Math.min(engineeredFeatures.workload_pressure, 20), max: 20, color: '#f59e0b' },
            { label: 'Engagement Score', value: engineeredFeatures.engagement_score, max: 10, color: '#10b981' },
          ].map(item => (
            <div key={item.label}>
              <div className="flex justify-between text-xs mb-1">
                <span className="text-gray-400">{item.label}</span>
                <span className="text-gray-300 font-medium">{item.value.toFixed(2)}</span>
              </div>
              <div className="h-1.5 bg-white/5 rounded-full overflow-hidden">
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
