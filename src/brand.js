export const BRAND = {
  colors: {
    background: '#0B0D11',
    text: '#F8F9FA',
    accent: '#FFB800',
    accentSecondary: '#FF3B30',
  },
  fonts: {
    title: '"Syne", "Arial", sans-serif',
    body: '"Plus Jakarta Sans", "Arial", sans-serif',
    mono: '"Space Mono", "Courier New", monospace',
  },
};

export const BRAND_CSS = `
  :root {
    --brand-background: ${BRAND.colors.background};
    --brand-text: ${BRAND.colors.text};
    --brand-accent: ${BRAND.colors.accent};
    --brand-accent-secondary: ${BRAND.colors.accentSecondary};
    --font-title: ${BRAND.fonts.title};
    --font-body: ${BRAND.fonts.body};
    --font-mono: ${BRAND.fonts.mono};
  }
`;
