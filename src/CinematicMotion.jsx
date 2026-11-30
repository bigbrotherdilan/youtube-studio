import React from 'react';
import {
  AbsoluteFill,
  Easing,
  interpolate,
  useCurrentFrame,
} from 'remotion';
import {BRAND} from './brand.js';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};

export const useMotionProgress = (duration, delay = 0) => {
  const frame = useCurrentFrame();
  return interpolate(frame, [delay, delay + duration], [0, 1], {
    ...clamp,
    easing: Easing.out(Easing.cubic),
  });
};

const CAMERA_PRESETS = {
  push: {from: 1.13, to: 1.035, x: 0, y: 0, rx: 0.35, ry: -0.45},
  drift: {from: 1.07, to: 1.12, x: -12, y: 8, rx: -0.25, ry: 0.4},
  orbit: {from: 1.12, to: 1.08, x: 10, y: -4, rx: 0.65, ry: 1.1},
  pull: {from: 1.16, to: 1.025, x: 0, y: 0, rx: -0.3, ry: 0.25},
};

export const CameraRig = ({children, duration, preset = 'push'}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, Math.max(1, duration)], [0, 1], {
    ...clamp,
    easing: Easing.inOut(Easing.cubic),
  });
  const move = CAMERA_PRESETS[preset] || CAMERA_PRESETS.push;
  const scale = move.from + (move.to - move.from) * p;
  const x = move.x * Math.sin(p * Math.PI);
  const y = move.y * Math.sin(p * Math.PI);
  const rx = move.rx * Math.sin(p * Math.PI);
  const ry = move.ry * Math.sin(p * Math.PI);
  return (
    <AbsoluteFill style={{perspective: 1500, overflow: 'hidden'}}>
      <AbsoluteFill
        style={{
          transformOrigin: '50% 50%',
          transform: `translate3d(${x}px, ${y}px, 0) scale(${scale}) rotateX(${rx}deg) rotateY(${ry}deg)`,
          transformStyle: 'preserve-3d',
          backfaceVisibility: 'hidden',
          willChange: 'transform',
        }}
      >
        {children}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const DepthAtmosphere = ({intensity = 1}) => {
  const frame = useCurrentFrame();
  const drift = Math.sin(frame / 42) * 1.8;
  return (
    <AbsoluteFill style={{pointerEvents: 'none', overflow: 'hidden'}}>
      <div style={{
        position: 'absolute', inset: 0,
        background: 'linear-gradient(180deg, rgba(11,13,17,.52) 0%, transparent 32%, transparent 58%, rgba(11,13,17,.7) 100%)',
      }} />
      <div style={{
        position: 'absolute', width: '78%', height: '45%', left: '11%',
        top: `${18 + drift}%`, borderRadius: '50%',
        background: `radial-gradient(ellipse, rgba(255,184,0,${0.10 * intensity}) 0%, rgba(255,184,0,0) 70%)`,
        filter: 'blur(42px)',
      }} />
      <div style={{
        position: 'absolute', inset: 0,
        boxShadow: 'inset 0 0 180px rgba(0,0,0,.32)',
      }} />
    </AbsoluteFill>
  );
};

export const RevealWipe = ({duration = 18}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, duration], [1, 0], {
    ...clamp,
    easing: Easing.inOut(Easing.quad),
  });
  return (
    <AbsoluteFill
      style={{
        pointerEvents: 'none',
        clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`,
        background: `linear-gradient(110deg, ${BRAND.colors.background} 0%, ${BRAND.colors.background} 82%, ${BRAND.colors.accent} 82.5%, rgba(255,184,0,0) 83.5%)`,
      }}
    />
  );
};
