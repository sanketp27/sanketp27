/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: {
        accent: {
          soft: 'var(--accent-soft)',
          bright: 'var(--accent-bright)',
          primary: 'var(--accent-primary)',
          deep: 'var(--accent-deep)',
          royal: 'var(--accent-royal)',
          ink: 'var(--accent-ink)',
          tint: 'var(--accent-tint)',
        },
        surface: {
          light: 'var(--bg-light)',
          dark: 'var(--bg-dark)',
          card: 'var(--surface-dark)',
        },
        borderSubtle: 'var(--border-subtle)',
        muted: 'var(--text-muted)',
        silver: 'var(--text-silver)',
        status: {
          live: 'var(--status-live)',
          mint: 'var(--status-mint)',
        },
      },
      fontFamily: {
        display: ['var(--font-display)'],
        body: ['var(--font-body)'],
      },
      transitionTimingFunction: {
        fudali: 'var(--ease-fudali)',
      },
    },
  },
  plugins: [],
};
