import { useEffect, useRef } from 'react';
import Plotly from 'plotly.js/dist/plotly.min.js';

const LAYOUT_BASE = {
  paper_bgcolor: 'rgba(0,0,0,0)',
  plot_bgcolor: 'rgba(0,0,0,0)',
  font: { color: '#94a3b8', family: 'Inter, sans-serif', size: 12 },
  margin: { t: 40, r: 20, b: 40, l: 50 },
  xaxis: { gridcolor: 'rgba(255,255,255,0.05)', zerolinecolor: 'rgba(255,255,255,0.1)' },
  yaxis: { gridcolor: 'rgba(255,255,255,0.05)', zerolinecolor: 'rgba(255,255,255,0.1)' },
};

const CONFIG = { displayModeBar: false, responsive: true };

/** Reusable hook that renders a Plotly chart into a ref'd div */
function usePlotly(ref, data, layout) {
  useEffect(() => {
    if (!ref.current || !data) return;
    Plotly.react(ref.current, data, { ...LAYOUT_BASE, ...layout }, CONFIG);
    const el = ref.current;
    return () => { Plotly.purge(el); };
  }, [ref, data, layout]);
}

/** Feature Importance Bar Chart */
export function FeatureImportanceChart({ data }) {
  const ref = useRef(null);

  const sorted = data && data.length > 0 ? [...data].reverse() : null;

  usePlotly(
    ref,
    sorted
      ? [{
          type: 'bar',
          orientation: 'h',
          x: sorted.map(d => d.importance),
          y: sorted.map(d => d.feature.replace(/_/g, ' ')),
          marker: {
            color: sorted.map((_, i) => {
              const colors = ['#6366f1', '#8b5cf6', '#a78bfa', '#c4b5fd', '#818cf8',
                '#6366f1', '#8b5cf6', '#a78bfa', '#c4b5fd', '#818cf8', '#6366f1', '#8b5cf6', '#a78bfa'];
              return colors[i % colors.length];
            }),
            line: { width: 0 },
          },
          hovertemplate: '<b>%{y}</b><br>Importance: %{x:.4f}<extra></extra>',
        }]
      : null,
    { height: 350, yaxis: { ...LAYOUT_BASE.yaxis, automargin: true }, xaxis: { ...LAYOUT_BASE.xaxis, title: 'SHAP Importance' } },
  );

  if (!data || data.length === 0) return null;

  return (
    <div className="glass-card p-5 animate-slide-up">
      <h3 className="text-lg font-bold mb-3 gradient-text">Feature Importance</h3>
      <div ref={ref} className="w-full" />
    </div>
  );
}

/** Burnout Trend Line Chart */
export function BurnoutTrendChart({ weeklyScores, weekLabels, trend }) {
  const ref = useRef(null);

  const lineColor = trend === 'increasing' ? '#ef4444' : trend === 'decreasing' ? '#10b981' : '#f59e0b';

  usePlotly(
    ref,
    weeklyScores && weeklyScores.length > 0
      ? [{
          type: 'scatter',
          mode: 'lines+markers',
          x: weekLabels,
          y: weeklyScores,
          line: { color: lineColor, width: 3, shape: 'spline' },
          marker: { size: 8, color: lineColor, line: { color: 'rgba(255,255,255,0.2)', width: 2 } },
          fill: 'tozeroy',
          fillcolor: `${lineColor}15`,
          hovertemplate: '<b>%{x}</b><br>Score: %{y:.1f}<extra></extra>',
        }]
      : null,
    {
      height: 280,
      yaxis: { ...LAYOUT_BASE.yaxis, title: 'Burnout Score', range: [0, 100] },
      shapes: weekLabels ? [
        { type: 'line', x0: weekLabels[0], x1: weekLabels[weekLabels.length - 1], y0: 70, y1: 70, line: { color: 'rgba(239,68,68,0.3)', width: 1, dash: 'dash' } },
        { type: 'line', x0: weekLabels[0], x1: weekLabels[weekLabels.length - 1], y0: 40, y1: 40, line: { color: 'rgba(245,158,11,0.3)', width: 1, dash: 'dash' } },
      ] : [],
    },
  );

  if (!weeklyScores || weeklyScores.length === 0) return null;

  return (
    <div className="glass-card p-5 animate-slide-up">
      <h3 className="text-lg font-bold mb-1 gradient-text">Burnout Trend</h3>
      <p className="text-xs text-gray-500 mb-3">
        Simulated weekly projection &bull; Trend:{' '}
        <span className={
          trend === 'increasing' ? 'text-red-400' : trend === 'decreasing' ? 'text-emerald-400' : 'text-amber-400'
        }>{trend}</span>
      </p>
      <div ref={ref} className="w-full" />
    </div>
  );
}

/** Stress vs Sleep Scatter */
export function StressVsSleepChart({ stressLevel, sleepHours, burnoutScore }) {
  const ref = useRef(null);

  // Generate synthetic comparison points
  const n = 30;
  const stressArr = Array.from({ length: n }, () => Math.round(Math.random() * 9 + 1));
  const sleepArr = Array.from({ length: n }, () => +(Math.random() * 7 + 3).toFixed(1));
  const burnoutArr = stressArr.map((s, i) => Math.round(s * 8 + (10 - sleepArr[i]) * 5 + Math.random() * 10));

  usePlotly(
    ref,
    stressLevel != null
      ? [
          {
            type: 'scatter',
            mode: 'markers',
            x: stressArr,
            y: sleepArr,
            marker: {
              size: burnoutArr.map(b => Math.max(6, b / 5)),
              color: burnoutArr,
              colorscale: [[0, '#10b981'], [0.5, '#f59e0b'], [1, '#ef4444']],
              showscale: true,
              colorbar: { title: { text: 'Burnout', font: { size: 10 } }, tickfont: { size: 9 } },
              line: { width: 1, color: 'rgba(255,255,255,0.1)' },
            },
            hovertemplate: 'Stress: %{x}<br>Sleep: %{y}h<extra></extra>',
            name: 'Students',
          },
          {
            type: 'scatter',
            mode: 'markers',
            x: [stressLevel],
            y: [sleepHours],
            marker: { size: 16, color: '#8b5cf6', symbol: 'diamond', line: { width: 2, color: '#fff' } },
            name: 'You',
            hovertemplate: '<b>Your Position</b><br>Stress: %{x}<br>Sleep: %{y}h<extra></extra>',
          },
        ]
      : null,
    {
      height: 300,
      xaxis: { ...LAYOUT_BASE.xaxis, title: 'Stress Level', range: [0, 11] },
      yaxis: { ...LAYOUT_BASE.yaxis, title: 'Sleep Hours', range: [2, 11] },
      showlegend: true,
      legend: { x: 0, y: 1.15, orientation: 'h', font: { size: 10 } },
    },
  );

  if (stressLevel == null) return null;

  return (
    <div className="glass-card p-5 animate-slide-up">
      <h3 className="text-lg font-bold mb-3 gradient-text">Stress vs Sleep Analysis</h3>
      <div ref={ref} className="w-full" />
    </div>
  );
}
