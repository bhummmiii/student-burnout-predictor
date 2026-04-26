import { useState } from 'react';

const FIELDS = [
  { key: 'study_hours', label: 'Study Hours / Day', min: 1, max: 14, step: 0.5, default: 6, icon: '📚', unit: 'hrs' },
  { key: 'sleep_hours', label: 'Sleep Hours / Night', min: 3, max: 10, step: 0.5, default: 7, icon: '😴', unit: 'hrs' },
  { key: 'screen_time', label: 'Screen Time / Day', min: 1, max: 12, step: 0.5, default: 4, icon: '📱', unit: 'hrs' },
  { key: 'assignments_per_week', label: 'Assignments / Week', min: 1, max: 10, step: 1, default: 5, icon: '📝', unit: '' },
  { key: 'attendance', label: 'Attendance', min: 40, max: 100, step: 1, default: 80, icon: '🏫', unit: '%' },
  { key: 'cgpa', label: 'CGPA', min: 2.0, max: 10.0, step: 0.1, default: 7.5, icon: '🎓', unit: '' },
  { key: 'stress_level', label: 'Stress Level', min: 1, max: 10, step: 1, default: 5, icon: '😰', unit: '/10' },
  { key: 'physical_activity', label: 'Exercise Days / Week', min: 0, max: 7, step: 1, default: 3, icon: '🏃', unit: 'days' },
  { key: 'social_interaction', label: 'Social Activity', min: 1, max: 10, step: 1, default: 5, icon: '👥', unit: '/10' },
];

export default function InputForm({ onSubmit, loading }) {
  const [values, setValues] = useState(
    Object.fromEntries(FIELDS.map(f => [f.key, f.default]))
  );
  const [moodText, setMoodText] = useState('');

  const handleChange = (key, val) => {
    setValues(prev => ({ ...prev, [key]: parseFloat(val) }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const payload = { ...values };
    if (moodText.trim()) payload.mood_text = moodText.trim();
    onSubmit(payload);
  };

  return (
    <form onSubmit={handleSubmit} className="glass-card p-6 animate-slide-up">
      <h2 className="text-xl font-bold mb-6 gradient-text">Student Profile</h2>

      <div className="space-y-5">
        {FIELDS.map(field => (
          <div key={field.key} className="group">
            <div className="flex items-center justify-between mb-1.5">
              <label className="text-sm font-medium text-gray-300 flex items-center gap-2">
                <span>{field.icon}</span>
                {field.label}
              </label>
              <span className="text-sm font-semibold text-accent-purple">
                {values[field.key]}{field.unit}
              </span>
            </div>
            <input
              type="range"
              min={field.min}
              max={field.max}
              step={field.step}
              value={values[field.key]}
              onChange={(e) => handleChange(field.key, e.target.value)}
              className="w-full"
            />
            <div className="flex justify-between text-xs text-gray-500 mt-0.5">
              <span>{field.min}</span>
              <span>{field.max}</span>
            </div>
          </div>
        ))}
      </div>

      {/* Mood text input */}
      <div className="mt-6">
        <label className="text-sm font-medium text-gray-300 flex items-center gap-2 mb-2">
          <span>💭</span> How are you feeling? (optional)
        </label>
        <textarea
          value={moodText}
          onChange={(e) => setMoodText(e.target.value)}
          placeholder="I've been feeling overwhelmed with exams..."
          rows={3}
          className="w-full bg-dark-800/60 border border-white/10 rounded-xl px-4 py-3 text-sm text-gray-200 placeholder-gray-500 focus:outline-none focus:border-accent-purple/50 transition-colors resize-none"
        />
      </div>

      {/* Submit button */}
      <button
        type="submit"
        disabled={loading}
        className="btn-primary w-full mt-6 flex items-center justify-center gap-2"
      >
        {loading ? (
          <>
            <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
            </svg>
            Analyzing...
          </>
        ) : (
          <>🔍 Predict Burnout Risk</>
        )}
      </button>
    </form>
  );
}
