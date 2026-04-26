/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        /* ── Surface / Background palette ──────────────── */
        surface: {
          50:  '#FFFFFF',
          100: '#FAF3E0',
          200: '#F2EADB',
          300: '#E6DDD0',
          400: '#D9CFC2',
          500: '#C4B9AB',
        },
        /* ── Primary: Dusty Blue ──────────────────────── */
        primary: {
          DEFAULT: '#4A6E84',
          light:   '#6D8EA0',
          dark:    '#3A5A6E',
        },
        /* ── Secondary: Sage Green ────────────────────── */
        secondary: {
          DEFAULT: '#8FA87B',
          light:   '#A3B18A',
          dark:    '#748A62',
        },
        /* ── Accent: Warm Terra Cotta ─────────────────── */
        accent: {
          DEFAULT: '#C4956A',
          light:   '#E6CCB2',
          dark:    '#A67B52',
        },
        /* ── Semantic Risk Colors (muted, intentional) ── */
        risk: {
          low:    '#6B9E7D',
          medium: '#C4956A',
          high:   '#BF7070',
        },
        /* ── Text hierarchy ───────────────────────────── */
        text: {
          DEFAULT:   '#2B2B2B',
          secondary: '#5A5A5A',
          muted:     '#8A8A8A',
        },
        /* ── Borders ──────────────────────────────────── */
        border: {
          DEFAULT: '#E0D5C3',
          light:   '#EDE4D6',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'glow': 'glow 2s ease-in-out infinite alternate',
        'slide-up': 'slideUp 0.5s ease-out',
        'fade-in': 'fadeIn 0.3s ease-out',
      },
      keyframes: {
        glow: {
          '0%': { boxShadow: '0 0 5px rgba(74,110,132,0.1)' },
          '100%': { boxShadow: '0 0 12px rgba(74,110,132,0.2)' },
        },
        slideUp: {
          '0%': { opacity: '0', transform: 'translateY(20px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
      },
      backdropBlur: {
        xs: '2px',
      },
    },
  },
  plugins: [],
}
