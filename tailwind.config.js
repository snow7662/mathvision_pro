module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
          900: '#1e3a8a'
        },
        math: {
          function: '#10b981',
          operator: '#f59e0b',
          number: '#6366f1',
          variable: '#ec4899'
        }
      },
      fontFamily: {
        'math': ['KaTeX_Math', 'Times New Roman', 'serif']
      }
    },
  },
  plugins: [],
}