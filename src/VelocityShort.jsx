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

const ACCENT = '#FFD23F';
const FPS = 30;

const useAnim = (start, end) => {
  const frame = useCurrentFrame();
  return interpolate(frame, [start, end], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
};

const Clip = ({src, children, zoom = 1.07}) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, 20], [zoom, 1], {
    extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <Video
        src={staticFile(src)}
        muted
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          transform: `scale(${scale})`,
        }}
      />
      {children}
    </AbsoluteFill>
  );
};

const Shade = ({bottom = false}) => (
  <AbsoluteFill
    style={{
      background: bottom
        ? 'linear-gradient(0deg, rgba(0,0,0,.85) 0%, rgba(0,0,0,0) 60%)'
        : 'linear-gradient(180deg, rgba(0,0,0,.7) 0%, rgba(0,0,0,0) 55%)',
    }}
  />
);

const Caption = ({children, delay = 0, size = 64, accent = false}) => {
  const p = useAnim(delay, delay + 12);
  return (
    <div
      style={{
        opacity: p,
        transform: `translateY(${(1 - p) * 46}px)`,
        fontFamily: 'Arial, Helvetica, sans-serif',
        fontSize: size,
        fontWeight: 900,
        color: accent ? ACCENT : '#fff',
        textAlign: 'center',
        lineHeight: 1.12,
        letterSpacing: -1,
        textShadow: '0 8px 30px rgba(0,0,0,.95)',
      }}
    >
      {children}
    </div>
  );
};

const Hook = () => {
  const p = useAnim(0, 14);
  return (
    <>
      <Shade />
      <AbsoluteFill
        style={{
          justifyContent: 'flex-start',
          alignItems: 'center',
          paddingTop: 260,
        }}
      >
        <div
          style={{
            opacity: p,
            transform: `translateY(${(1 - p) * 70}px) scale(${0.94 + p * 0.06})`,
            fontFamily: 'Arial, Helvetica, sans-serif',
            fontSize: 92,
            fontWeight: 900,
            color: '#fff',
            textAlign: 'center',
            lineHeight: 1.05,
            textShadow: '0 10px 34px rgba(0,0,0,.95)',
          }}
        >
          THIS 3D SITE
          <br />
          <span style={{color: ACCENT}}>IS INSANE</span>
        </div>
      </AbsoluteFill>
    </>
  );
};

const Interstitial = () => {
  const p = useAnim(0, 10);
  const out = useAnim(46, 60);
  return (
    <AbsoluteFill
      style={{
        backgroundColor: '#050505',
        justifyContent: 'center',
        alignItems: 'center',
        opacity: p * (1 - out),
      }}
    >
      <div
        style={{
          fontFamily: 'Arial, Helvetica, sans-serif',
          fontSize: 112,
          fontWeight: 900,
          color: '#fff',
          textAlign: 'center',
          lineHeight: 1.05,
        }}
      >
        BUT THAT&apos;S
        <br />
        <span style={{color: ACCENT}}>NOT ALL</span>
      </div>
    </AbsoluteFill>
  );
};

const CTA = () => {
  const frame = useCurrentFrame();
  const pop = spring({
    frame: frame - 18,
    fps: FPS,
    config: {damping: 12},
  });
  return (
    <>
      <Shade bottom />
      <AbsoluteFill
        style={{
          justifyContent: 'flex-end',
          alignItems: 'center',
          paddingBottom: 430,
        }}
      >
        <Caption size={70}>Full build breakdown</Caption>
        <Caption size={70} accent delay={8}>
          on the channel
        </Caption>
        <div
          style={{
            marginTop: 46,
            transform: `scale(${pop})`,
            backgroundColor: '#FF0033',
            color: '#fff',
            padding: '24px 74px',
            borderRadius: 18,
            fontFamily: 'Arial, Helvetica, sans-serif',
            fontSize: 62,
            fontWeight: 900,
            boxShadow: '0 14px 40px rgba(255,0,51,.45)',
          }}
        >
          SUBSCRIBE
        </div>
      </AbsoluteFill>
    </>
  );
};

const Brand = () => (
  <div
    style={{
      position: 'absolute',
      top: 58,
      left: 64,
      fontFamily: 'Arial, Helvetica, sans-serif',
      fontSize: 30,
      fontWeight: 900,
      letterSpacing: 5,
      color: '#fff',
      opacity: 0.85,
      textShadow: '0 4px 14px rgba(0,0,0,.9)',
    }}
  >
    VELOCITY ZERO
  </div>
);

const Progress = ({duration}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end'}}>
      <div style={{height: 10, backgroundColor: 'rgba(255,255,255,.22)'}}>
        <div
          style={{
            height: '100%',
            width: `${(frame / duration) * 100}%`,
            backgroundColor: ACCENT,
          }}
        />
      </div>
    </AbsoluteFill>
  );
};

export const VelocityShort = () => {
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <Audio src={staticFile('3d-website.mp4')} />

      <Sequence from={0} durationInFrames={84}>
        <Clip src="hook.mp4">
          <Hook />
        </Clip>
      </Sequence>

      <Sequence from={84} durationInFrames={240}>
        <Clip src="config.mp4">
          <Shade />
          <AbsoluteFill
            style={{
              justifyContent: 'flex-end',
              alignItems: 'center',
              paddingBottom: 300,
              paddingLeft: 64,
              paddingRight: 64,
            }}
          >
            <Caption size={68}>Change the paint.</Caption>
            <Caption size={68} accent delay={8}>
              Watch it render live.
            </Caption>
          </AbsoluteFill>
        </Clip>
      </Sequence>

      <Sequence from={324} durationInFrames={60}>
        <Interstitial />
      </Sequence>

      <Sequence from={384} durationInFrames={240}>
        <Clip src="tech.mp4">
          <Shade />
          <AbsoluteFill
            style={{
              justifyContent: 'flex-end',
              alignItems: 'center',
              paddingBottom: 300,
              paddingLeft: 64,
              paddingRight: 64,
            }}
          >
            <Caption size={66}>Hover a part.</Caption>
            <Caption size={66} accent delay={8}>
              See the engineering.
            </Caption>
          </AbsoluteFill>
        </Clip>
      </Sequence>

      <Sequence from={624} durationInFrames={240}>
        <Clip src="hero.mp4">
          <Shade />
          <AbsoluteFill
            style={{
              justifyContent: 'flex-end',
              alignItems: 'center',
              paddingBottom: 300,
              paddingLeft: 64,
              paddingRight: 64,
            }}
          >
            <Caption size={66}>Cinematic. Interactive.</Caption>
            <Caption size={66} accent delay={8}>
              Running in your browser.
            </Caption>
          </AbsoluteFill>
        </Clip>
      </Sequence>

      <Sequence from={864} durationInFrames={246}>
        <Clip src="cta.mp4">
          <CTA />
        </Clip>
      </Sequence>

      <Brand />
      <Progress duration={1110} />
    </AbsoluteFill>
  );
};
