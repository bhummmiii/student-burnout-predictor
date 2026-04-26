export default function SentimentDisplay({ sentiment }) {
  if (!sentiment) return null;

  const moodColors = {
    positive: { bg: 'bg-emerald-500/10', border: 'border-emerald-500/20', text: 'text-emerald-400' },
    negative: { bg: 'bg-red-500/10', border: 'border-red-500/20', text: 'text-red-400' },
    neutral: { bg: 'bg-gray-500/10', border: 'border-gray-500/20', text: 'text-gray-400' },
  };

  const colors = moodColors[sentiment.mood] || moodColors.neutral;

  return (
    <div className={`glass-card p-5 animate-slide-up ${colors.bg} border ${colors.border}`}>
      <h3 className="text-lg font-bold mb-3 gradient-text">Mood Analysis</h3>

      <div className="flex items-center gap-4 mb-4">
        <span className="text-4xl">{sentiment.mood_emoji}</span>
        <div>
          <p className={`text-lg font-semibold capitalize ${colors.text}`}>{sentiment.mood}</p>
          <p className="text-xs text-gray-400">{sentiment.summary}</p>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3">
        <div className="p-3 rounded-xl bg-dark-800/40">
          <p className="text-xs text-gray-500 mb-1">Polarity</p>
          <p className="text-sm font-semibold text-gray-200">{sentiment.polarity.toFixed(3)}</p>
          <div className="h-1 mt-2 bg-white/5 rounded-full overflow-hidden">
            <div
              className="h-full rounded-full transition-all duration-500"
              style={{
                width: `${(sentiment.polarity + 1) / 2 * 100}%`,
                backgroundColor: sentiment.polarity > 0 ? '#10b981' : '#ef4444',
              }}
            />
          </div>
        </div>
        <div className="p-3 rounded-xl bg-dark-800/40">
          <p className="text-xs text-gray-500 mb-1">Subjectivity</p>
          <p className="text-sm font-semibold text-gray-200">{sentiment.subjectivity.toFixed(3)}</p>
          <div className="h-1 mt-2 bg-white/5 rounded-full overflow-hidden">
            <div
              className="h-full rounded-full bg-accent-purple transition-all duration-500"
              style={{ width: `${sentiment.subjectivity * 100}%` }}
            />
          </div>
        </div>
      </div>
    </div>
  );
}
