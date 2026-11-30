import design from '../ytb-edit-kit/brand/design.json' with {type: 'json'};

export const BRAND = {
  colors: {
    background: design.background,
    text: design.text,
    accent: design.accent,
    accentSecondary: design.accent_2,
  },
  fonts: {
    title: '"' + design.font_title + '", Arial, sans-serif',
    body: '"' + design.font_body + '", Arial, sans-serif',
    mono: '"' + design.font_mono + '", "Courier New", monospace',
  },
};
