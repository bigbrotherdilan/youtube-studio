# Remotion reference

Remotion: videos as React components, rendered via headless Chrome + FFmpeg. Requires Node.js. Licence is source-available: free for individuals and small teams, a company licence is needed above thresholds (see remotion.pro/license) - mention this when the user is building for a company.

## Setup
```bash
npx create-video@latest          # choose blank or a template
npm run dev                      # Remotion Studio (preview + timeline)
npx remotion render <CompId> out/video.mp4
npx remotion still <CompId> --frame=60 out/frame.png   # cheap check
npx remotion render <CompId> --frames=0-89              # partial range
npx remotion render <CompId> --codec=prores             # for further editing
```
Official agent skills exist: `npx skills add remotion-dev/skills` (check current docs). If installed, defer to them.

## Core API
```tsx
// src/Root.tsx
import {Composition} from 'remotion';
import {MyVideo} from './MyVideo';
export const RemotionRoot = () => (
  <Composition id="MyVideo" component={MyVideo}
    durationInFrames={900} fps={30} width={1920} height={1080}
    defaultProps={{title: 'Hello'}} />
);
```
```tsx
import {AbsoluteFill, Sequence, OffthreadVideo, Audio, staticFile,
        useCurrentFrame, useVideoConfig, interpolate, spring, Easing} from 'remotion';

export const MyVideo: React.FC<{title: string}> = ({title}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const pop = spring({frame, fps, config: {damping: 12}});
  const fade = interpolate(frame, [0, 15], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill>
      <OffthreadVideo src={staticFile('main.mp4')} />
      <Sequence from={30} durationInFrames={90}>
        <h1 style={{opacity: fade, transform: `scale(${pop})`}}>{title}</h1>
      </Sequence>
      <Audio src={staticFile('music.mp3')} volume={0.15} />
    </AbsoluteFill>
  );
};
```
- Time unit is **frames**: seconds * fps. Build a helper `const s = (sec) => Math.round(sec * fps)`.
- `<Sequence from>` shifts `useCurrentFrame()` to start at 0 inside - write each scene as if it starts at frame 0.
- `<Series>` for back-to-back scenes; `<TransitionSeries>` from `@remotion/transitions` for fades/slides/wipes.
- Trim footage: `<OffthreadVideo startFrom={90} endAt={450} />` (frames of the source) - check current docs, newer versions use `trimBefore` / `trimEnd`.
- Variable duration from content: `calculateMetadata` on `<Composition>` to derive duration from props or from media length.
- Fonts: `@remotion/google-fonts/<Font>` or `@remotion/fonts` + `delayRender`; images: `<Img>` (never plain `<img>` - it may not be loaded when the frame is captured).
- Captions: `@remotion/captions` + `@remotion/install-whisper-cpp` (local transcription) or any transcript with word timestamps; render with `createTikTokStyleCaptions` to group words into pages.
- Audio visualisation: `@remotion/media-utils` (`useAudioData`, `visualizeAudio`).
- Rendering at scale: `@remotion/lambda` / `@remotion/cloudrun`.

## Rules
- All animation derives from `useCurrentFrame()`. **Do not** use CSS transitions/animations, `setTimeout`, `Date.now()`, or unseeded `Math.random()` (use `random('seed')` from remotion).
- Anything async that must finish before a frame is captured needs `delayRender()` / `continueRender()`.
- Keep `fps`, `width`, `height` and `durationInFrames` consistent between `<Composition>` and the footage.
- Zod schemas on `defaultProps` give editable props in the Studio sidebar.

## Debugging
- Video flicker/blank frames -> using `<Video>` for heavy footage; switch to `<OffthreadVideo>`; or re-encode source to constant frame rate.
- Font pop-in -> not awaited; use google-fonts helper.
- Render timeout -> reduce `--concurrency`, lower image sizes, or use `--timeout`.
- Colours/alpha: for transparent overlays render `--codec=prores --prores-profile=4444` or `--codec=vp8/vp9 --image-format=png --pixel-format=yuva420p`.
