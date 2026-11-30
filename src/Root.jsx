import React from 'react';
import {Composition} from 'remotion';
import {VelocityShort} from './VelocityShort.jsx';

export const RemotionRoot = () => {
  return (
    <Composition
      id="VelocityShort"
      component={VelocityShort}
      durationInFrames={1110}
      fps={30}
      width={1080}
      height={1920}
    />
  );
};
