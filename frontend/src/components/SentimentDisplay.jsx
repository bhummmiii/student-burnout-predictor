export default function SentimentDisplay({ sentiment }) {
  if (!sentiment) return null;

  const moodColors = {
    positive: { bg: 'bg-risk-low/10', border: 'border-risk-low/20', text: 'text-risk-low' },
    negative: { bg: 'bg-risk-high/10', border: 'border-risk-high/20', text: 'text-risk-high' },
    neutral: { bg: 'bg-surface-300/40', border: 'border-border', text: 'text-text-secondary' },
  };

  const colors = moodColors[sentiment.mood] || moodColors.neutral;

  return (
    <div className={`glass-card p-5 animate-slide-up ${colors.bg} border ${colors.border}`}>
      <h3 className="text-lg font-bold mb-3 gradient-text">Mood Analysis</h3>

      <div className="flex items-center gap-4 mb-4">
        <span className="text-4xl">{sentiment.mood_emoji}</span>
        <div>
          <p className={`text-lg font-semibold capitalize ${colors.text}`}>{sentiment.mood}</p>
          <p className="text-xs text-text-muted">{sentiment.summary}</p>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-3">
        <div className="p-3 rounded-xl bg-surface-200">
          <p className="text-xs text-text-muted mb-1">Polarity</p>
          <p className="text-sm font-semibold text-text">{sentiment.polarity.toFixed(3)}</p>
          <div className="h-1 mt-2 bg-surface-300 rounded-full overflow-hidden">
            <div
              className="h-full rounded-full transition-all duration-500"
              style={{
                width: `${(sentiment.polarity + 1) / 2 * 100}%`,
                backgroundColor: sentiment.polarity > 0 ? '#6B9E7D' : '#BF7070',
              }}
            />
          </div>
        </div>
        <div className="p-3 rounded-xl bg-surface-200">
          <p className="text-xs text-text-muted mb-1">Subjectivity</p>
          <p className="text-sm font-semibold text-text">{sentiment.subjectivity.toFixed(3)}</p>
          <div className="h-1 mt-2 bg-surface-300 rounded-full overflow-hidden">
            <div
              className="h-full rounded-full bg-primary transition-all duration-500"
              style={{ width: `${sentiment.subjectivity * 100}%` }}
            />
          </div>
        </div>
      </div>
    </div>
  );
}
