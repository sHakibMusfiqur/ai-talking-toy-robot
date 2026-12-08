module.exports = {
  content: [
    "backend/templates/**/*.html",
    "backend/static/js/**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        /* Cherry Cola accent — token names stay `gold` so no template
           changes; values come from the theme variables declared in
           frontend/styles/input.css (dark default, light via
           prefers-color-scheme). The rgb(var(--x) / <alpha-value>)
           pattern keeps every existing opacity modifier working. */
        gold: {
          DEFAULT: "rgb(var(--color-gold) / <alpha-value>)",
          hover: "rgb(var(--color-gold-hover) / <alpha-value>)",
          light: "rgb(var(--color-gold-light) / <alpha-value>)",
          deep: "rgb(var(--color-gold-deep) / <alpha-value>)",
          muted: "rgb(var(--color-gold-muted) / <alpha-value>)",
        },
        /* Near-black page + charcoal/cherry glass surfaces */
        base: "rgb(var(--color-base) / <alpha-value>)",
        shell: "rgb(var(--color-shell) / <alpha-value>)",
        surface: "rgb(var(--color-surface) / <alpha-value>)",
        raised: "rgb(var(--color-raised) / <alpha-value>)",
        /* Translucent borders carry their own alpha (theme values) */
        line: "var(--color-line)",
        "line-strong": "var(--color-line-strong)",
        /* Text: white/soft gray (dark) or near-black/dark gray (light) */
        body: "rgb(var(--color-body) / <alpha-value>)",
        muted: "rgb(var(--color-muted) / <alpha-value>)",
        faint: "rgb(var(--color-faint) / <alpha-value>)",
        /* Functional status (theme-aware for light contrast) */
        ok: "rgb(var(--color-ok) / <alpha-value>)",
        warn: "rgb(var(--color-warn) / <alpha-value>)",
        bad: "rgb(var(--color-bad) / <alpha-value>)",
        info: "rgb(var(--color-info) / <alpha-value>)",
        /* Warm ivory for light-on-dark contrast surfaces (unused in UI) */
        ivory: {
          DEFAULT: "#F7F3EA",
          deep: "#EDE7DA",
        },
      },
      fontFamily: {
        sans: [
          "Inter",
          "ui-sans-serif",
          "system-ui",
          "-apple-system",
          "BlinkMacSystemFont",
          '"Segoe UI"',
          "sans-serif",
        ],
        /* Elegant display serif for headings (local stack, offline-safe) */
        display: [
          '"Iowan Old Style"',
          '"Palatino Linotype"',
          "Palatino",
          '"Book Antiqua"',
          "Georgia",
          "serif",
        ],
        mono: [
          "ui-monospace",
          "SFMono-Regular",
          '"SF Mono"',
          "Menlo",
          "Consolas",
          "monospace",
        ],
      },
      boxShadow: {
        panel: "0 10px 40px -12px rgba(0, 0, 0, 0.65)",
        "gold-glow": "0 0 26px -8px rgb(var(--color-gold) / 0.4)",
        "gold-ambient":
          "0 24px 60px -28px rgb(var(--color-gold) / 0.28), 0 18px 40px -24px rgba(0, 0, 0, 0.8)",
      },
    },
  },
  plugins: [],
};
