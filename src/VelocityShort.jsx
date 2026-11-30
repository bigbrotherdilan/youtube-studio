import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Easing,
  Video,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
} from 'remotion';
import {BRAND} from './brand.js';
import {CameraRig, DepthAtmosphere, RevealWipe} from './CinematicMotion.jsx';

const FPS = 30;
const ACCENT = BRAND.colors.accent;

const useAnim = (start, end) => {
  const frame = useCurrentFrame();
  return interpolate(frame, [start, end], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
};

const Clip = ({src, children, zoom = 1.07, camera = 'push', duration = 240}) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 24], [zoom, 1.015], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.colors.background, overflow: 'hidden'}}>
      <CameraRig duration={duration} preset={camera}>
        <Video
          src={staticFile(src)}
          muted
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
            transform: `scale(${scale})`,
            filter: 'saturate(.94) contrast(1.04)',
          }}
        />
      </CameraRig>
      <DepthAtmosphere intensity={0.85} />
      {children}
    </AbsoluteFill>
  );
};

const Shade = ({bottom = false}) => (
  <AbsoluteFill
    style={{
      background: bottom
        ? 'linear-gradient(0deg, rgba(11,13,17,.92) 0%, rgba(11,13,17,.08) 62%, transparent 100%)'
        : 'linear-gradient(180deg, rgba(11,13,17,.72) 0%, rgba(11,13,17,0) 54%)',
    }}
  />
);

const Caption = ({children, delay = 0, size = 64, accent = false, mono = false}) => {
  const p = useAnim(delay, delay + 14);
  const settle = useAnim(delay + 10, delay + 25);
  return (
    <div
      style={{
        opacity: p,
        transform: `translate3d(0,${(1 - p) * 42}px,0) scale(${0.985 + settle * 0.015})`,
        fontFamily: mono ? BRAND.fonts.mono : BRAND.fonts.body,
        fontSize: size,
        fontWeight: mono ? 700 : 800,
        color: accent ? ACCENT : BRAND.colors.text,
        textAlign: 'center',
        lineHeight: 1.12,
        letterSpacing: mono ? 0 : -1.5,
        textShadow: '0 8px 34px rgba(0,0,0,.92)',
        maxWidth: '100%',
      }}
    >
      {children}
    </div>
  );
};

const Hook = () => {
  const p = useAnim(0, 14);
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 20], [0.92, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
    easing: Easing.out(Easing.back(1.25)),
  });
  return (
    <>
      <Shade />
      <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', paddingTop: 260}}>
        <div style={{
          opacity: p,
          transform: `translate3d(0,${(1 - p) * 70}px,0) scale(${scale})`,
          fontFamily: BRAND.fonts.title,
          fontSize: 92,
          fontWeight: 800,
          color: BRAND.colors.text,
          textAlign: 'center',
          lineHeight: 1.05,
          letterSpacing: -3,
          textShadow: '0 10px 38px rgba(0,0,0,.96)',
        }}>
          THIS 3D SITE
          <br />
          <span style={{color: ACCENT}}>IS INSANE</span>
        </div>
      </AbsoluteFill>
      <RevealWipe duration={16} />
    </>
  );
};

const Interstitial = () => {
  const p = useAnim(0, 10);
  const out = useAnim(46, 60);
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 60], [1.06, 0.98], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill
      style={{
        background: 'radial-gradient(ellipse at 50% 45%, #242016 0%, #0B0D11 58%, #050608 100%)',
        justifyContent: 'center',
        alignItems: 'center',
        opacity: p * (1 - out),
        transform: `scale(${scale})`,
      }}
    >
      <div style={{
        fontFamily: BRAND.fonts.title,
        fontSize: 112,
        fontWeight: 800,
        color: BRAND.colors.text,
        textAlign: 'center',
        lineHeight: 1.05,
        letterSpacing: -3,
        textShadow: '0 0 44px rgba(255,184,0,.14)',
      }}>
        BUT THAT&apos;S
        <br />
        <span style={{color: ACCENT}}>NOT ALL</span>
      </div>
      <div style={{
        position: 'absolute', bottom: 690, width: 180, height: 5,
        borderRadius: 99, background: ACCENT, opacity: p,
        boxShadow: '0 0 24px rgba(255,184,0,.5)',
      }} />
    </AbsoluteFill>
  );
};

const CTA = () => {
  const frame = useCurrentFrame();
  const pop = spring({
    frame: frame - 18,
    fps: FPS,
    config: {damping: 13, stiffness: 140, mass: 0.8},
  });
  const glow = 0.3 + Math.sin(frame / 11) * 0.08;
  return (
    <>
      <Shade bottom />
      <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 430}}>
        <Caption size={70}>Full build breakdown</Caption>
        <Caption size={70} accent delay={8}>on the channel</Caption>
        <div style={{
          marginTop: 46,
          transform: `translateY(${(1 - pop) * 24}px) scale(${pop})`,
          background: ACCENT,
          color: BRAND.colors.background,
          padding: '24px 74px',
          borderRadius: 18,
          fontFamily: BRAND.fonts.title,
          fontSize: 62,
          fontWeight: 800,
          letterSpacing: -1,
          boxShadow: `0 14px 48px rgba(255,184,0,${glow})`,
        }}>
          SUBSCRIBE
        </div>
      </AbsoluteFill>
    </>
  );
};

const Brand = () => (
  <div style={{
    position: 'absolute',
    top: 58,
    left: 64,
    fontFamily: BRAND.fonts.title,
    fontSize: 30,
    fontWeight: 800,
    letterSpacing: 4,
    color: BRAND.colors.text,
    opacity: 0.9,
    textShadow: '0 4px 16px rgba(0,0,0,.9)',
  }}>
    VELOCITY ZERO
  </div>
);

const Progress = ({duration}) => {
  const frame = useCurrentFrame();
  const width = interpolate(frame, [0, duration], [0, 100], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end'}}>
      <div style={{height: 8, backgroundColor: 'rgba(248,249,250,.18)'}}>
        <div style={{
          height: '100%', width: `${width}%`,
          background: `linear-gradient(90deg, ${ACCENT}, #FFD66B)`,
          boxShadow: '0 0 16px rgba(255,184,0,.45)',
        }} />
      </div>
    </AbsoluteFill>
  );
};

export const VelocityShort = () => {
  return (
    <AbsoluteFill style={{backgroundColor: BRAND.colors.background}}>
      <Audio src={staticFile('3d-website.mp4')} />

      <Sequence from={0} durationInFrames={84}>
        <Clip src="hook.mp4" duration={84} camera="push">
          <Hook />
        </Clip>
      </Sequence>

      <Sequence from={84} durationInFrames={240}>
        <Clip src="config.mp4" duration={240} camera="drift">
          <Shade />
          <AbsoluteFill style={{
            justifyContent: 'flex-end', alignItems: 'center',
            paddingBottom: 300, paddingLeft: 64, paddingRight: 64,
          }}>
            <Caption size={68}>Change the paint.</Caption>
            <Caption size={68} accent delay={8}>Watch it render live.</Caption>
          <RevealWipe duration={14} />
          </AbsoluteFill>
        </Clip>
      </Sequence>

      <Sequence from={324} durationInFrames={60}>
        <Interstitial />
      </Sequence>

      <Sequence from={384} durationInFrames={240}>
        <Clip src="tech.mp4" duration={240} camera="orbit">
          <Shade />
          <AbsoluteFill style={{
            justifyContent: 'flex-end', alignItems: 'center',
            paddingBottom: 300, paddingLeft: 64, paddingRight: 64,
          }}>
            <Caption size={66}>Hover a part.</Caption>
            <Caption size={66} accent delay={8}>See the engineering.</Caption>
          <RevealWipe duration={14} />
          </AbsoluteFill>
        </Clip>
      </Sequence>

      <Sequence from={624} durationInFrames={240}>
        <Clip src="hero.mp4" duration={240} camera="pull">
          <Shade />
          <AbsoluteFill style={{
            justifyContent: 'flex-end', alignItems: 'center',
            paddingBottom: 300, paddingLeft: 64, paddingRight: 64,
          }}>
            <Caption size={66}>Cinematic. Interactive.</Caption>
            <Caption size={66} accent delay={8}>Running in your browser.</Caption>
          <RevealWipe duration={14} />
          </AbsoluteFill>
        </Clip>
      </Sequence>

      <Sequence from={864} durationInFrames={246}>
        <Clip src="cta.mp4" duration={246} camera="push">
          <CTA />
          <RevealWipe duration={16} />
        </Clip>
      </Sequence>

      <Brand />
      <Progress duration={1110} />
    </AbsoluteFill>
  );
};
