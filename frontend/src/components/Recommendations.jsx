export default function Recommendations({ suggestions, riskLevel }) {
  if (!suggestions || suggestions.length === 0) return null;

  const borderColor = riskLevel === 'HIGH' ? 'border-red-500/20' : riskLevel === 'MEDIUM' ? 'border-amber-500/20' : 'border-emerald-500/20';

  return (
    <div className="glass-card p-6 animate-slide-up">
      <h2 className="text-xl font-bold mb-4 gradient-text">Personalized Recommendations</h2>
      <div className="space-y-3">
        {suggestions.map((suggestion, i) => (
          <div
            key={i}
            className={`flex items-start gap-3 p-3 rounded-xl bg-dark-800/40 border ${borderColor} transition-all duration-300 hover:bg-dark-700/40`}
          >
            <span className="text-lg flex-shrink-0 mt-0.5">
              {suggestion.charAt(0) === '🛏' || suggestion.charAt(0) === '📵' || suggestion.charAt(0) === '🧘' ||
               suggestion.charAt(0) === '📝' || suggestion.charAt(0) === '💬' || suggestion.charAt(0) === '🏃' ||
               suggestion.charAt(0) === '🧗' || suggestion.charAt(0) === '🚴' || suggestion.charAt(0) === '📱' ||
               suggestion.charAt(0) === '👁' || suggestion.charAt(0) === '📖' || suggestion.charAt(0) === '👥' ||
               suggestion.charAt(0) === '☕' || suggestion.charAt(0) === '🤝' || suggestion.charAt(0) === '⏰' ||
               suggestion.charAt(0) === '📋' || suggestion.charAt(0) === '🎯' || suggestion.charAt(0) === '📚' ||
               suggestion.charAt(0) === '🗓' || suggestion.charAt(0) === '👨' || suggestion.charAt(0) === '📊' ||
               suggestion.charAt(0) === '🗂' || suggestion.charAt(0) === '🏫' || suggestion.charAt(0) === '💡'
                ? '' : '💡'}
            </span>
            <p className="text-sm text-gray-300 leading-relaxed">{suggestion}</p>
          </div>
        ))}
      </div>

      {riskLevel === 'HIGH' && (
        <div className="mt-4 p-3 rounded-xl bg-red-500/10 border border-red-500/20">
          <p className="text-xs text-red-300">
            ⚠️ <strong>High risk detected.</strong> Consider reaching out to a counselor or mental health professional for additional support.
          </p>
        </div>
      )}
    </div>
  );
}
