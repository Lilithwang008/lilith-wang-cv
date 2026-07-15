import React, { useState, useRef, useCallback, useEffect } from 'react';

interface AudioPlayerProps {
  sceneIndex: number;
}

const AudioPlayer: React.FC<AudioPlayerProps> = ({ sceneIndex }) => {
  const [isPlaying, setIsPlaying] = useState(false);
  const [volume, setVolume] = useState(0.8);
  const [currentTime, setCurrentTime] = useState(0);
  const audioContextRef = useRef<AudioContext | null>(null);
  const activeNodesRef = useRef<OscillatorNode[]>([]);
  const intervalRef = useRef<number | null>(null);
  const startTimeRef = useRef<number>(0);

  const clearAllNodes = useCallback(() => {
    activeNodesRef.current.forEach(node => {
      try { node.stop(); } catch (e) {}
    });
    activeNodesRef.current = [];
  }, []);

  const playTone = useCallback((freq: number, duration: number, type: OscillatorType = 'sine', vol: number = 0.3) => {
    if (!audioContextRef.current) return;
    const ctx = audioContextRef.current;
    const now = ctx.currentTime;
    
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    
    gain.gain.setValueAtTime(0, now);
    gain.gain.linearRampToValueAtTime(vol * volume, now + 0.03);
    gain.gain.exponentialRampToValueAtTime(0.001, now + duration);
    
    osc.connect(gain);
    gain.connect(ctx.destination);
    
    osc.start(now);
    osc.stop(now + duration);
    activeNodesRef.current.push(osc);
  }, [volume]);

  const playDrone = useCallback(() => {
    if (!audioContextRef.current) return;
    const ctx = audioContextRef.current;
    
    [130.81, 164.81, 196.00, 261.63].forEach((freq) => {
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      
      osc.type = 'sine';
      osc.frequency.setValueAtTime(freq, ctx.currentTime);
      gain.gain.setValueAtTime(volume * 0.15, ctx.currentTime);
      
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start(ctx.currentTime);
      activeNodesRef.current.push(osc);
    });
  }, [volume]);

  const playSceneMusic = useCallback((scene: number) => {
    const scenes = [
      [261.63, 293.66, 329.63, 261.63],
      [329.63, 349.23, 392.00, 349.23],
      [392.00, 440.00, 493.88, 440.00],
      [440.00, 493.88, 523.25, 493.88],
      [523.25, 587.33, 659.25, 587.33],
      [261.63, 329.63, 392.00, 261.63]
    ];
    
    const pattern = scenes[scene % scenes.length];
    let delay = 0;
    
    pattern.forEach((freq, i) => {
      setTimeout(() => {
        playTone(freq, 1.2, 'sine', 0.5);
        if (i === 2) playTone(freq / 2, 2, 'triangle', 0.2);
      }, delay);
      delay += 600;
    });
    
    setTimeout(() => {
      playTone(80, 0.1, 'square', 0.3);
    }, delay + 200);
  }, [playTone]);

  const playActionSound = useCallback(() => {
    playTone(150, 0.1, 'sawtooth', 0.6);
    setTimeout(() => playTone(100, 0.2, 'triangle', 0.4), 50);
  }, [playTone]);

  const handlePlay = useCallback(() => {
    if (!audioContextRef.current) {
      audioContextRef.current = new AudioContext();
    }
    
    const ctx = audioContextRef.current;
    if (ctx.state === 'suspended') {
      ctx.resume();
    }
    
    startTimeRef.current = ctx.currentTime;
    clearAllNodes();
    playDrone();
    playSceneMusic(sceneIndex);
    
    intervalRef.current = window.setInterval(() => {
      playSceneMusic(sceneIndex);
    }, 4000);
    
    setIsPlaying(true);
  }, [sceneIndex, clearAllNodes, playDrone, playSceneMusic]);

  const handlePause = useCallback(() => {
    clearAllNodes();
    if (intervalRef.current) {
      clearInterval(intervalRef.current);
      intervalRef.current = null;
    }
    setIsPlaying(false);
  }, [clearAllNodes]);

  const handleToggle = useCallback(() => {
    if (isPlaying) {
      handlePause();
    } else {
      handlePlay();
    }
  }, [isPlaying, handlePlay, handlePause]);

  useEffect(() => {
    if (isPlaying && audioContextRef.current) {
      const update = () => {
        if (audioContextRef.current) {
          setCurrentTime(audioContextRef.current.currentTime - startTimeRef.current);
          requestAnimationFrame(update);
        }
      };
      requestAnimationFrame(update);
    }
  }, [isPlaying]);

  useEffect(() => {
    if (isPlaying) {
      playActionSound();
    }
  }, [sceneIndex, isPlaying, playActionSound]);

  useEffect(() => {
    return () => {
      handlePause();
      if (audioContextRef.current) {
        audioContextRef.current.close();
      }
    };
  }, [handlePause]);

  const formatTime = (time: number) => {
    const m = Math.floor(time / 60);
    const s = Math.floor(time % 60);
    return `${m}:${s.toString().padStart(2, '0')}`;
  };

  return (
    <div className="fixed bottom-6 left-1/2 transform -translate-x-1/2 z-50">
      <div className="bg-gray-800/90 backdrop-blur-md rounded-full px-6 py-3 flex items-center gap-4 shadow-2xl border border-purple-500/40">
        <button
          onClick={handleToggle}
          className="w-12 h-12 rounded-full bg-gradient-to-r from-purple-500 to-pink-500 flex items-center justify-center text-white hover:from-purple-400 hover:to-pink-400 transition-all hover:scale-110 shadow-lg shadow-purple-500/30"
        >
          {isPlaying ? (
            <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 24 24">
              <path d="M6 4h4v16H6V4zm8 0h4v16h-4V4z" />
            </svg>
          ) : (
            <svg className="w-6 h-6 ml-1" fill="currentColor" viewBox="0 0 24 24">
              <path d="M8 5v14l11-7z" />
            </svg>
          )}
        </button>

        <div className="flex flex-col min-w-[140px]">
          <div className="flex items-center gap-2">
            <span className="text-xs text-gray-400 font-medium">焚天琴·仙侠配乐</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="text-xs text-gray-500">{formatTime(currentTime)}</span>
            <div className="flex-1 h-1.5 bg-gray-600 rounded-full overflow-hidden">
              <div
                className="h-full bg-gradient-to-r from-purple-500 to-pink-500 transition-all duration-300"
                style={{ width: `${Math.min((currentTime % 4) / 4 * 100, 100)}%` }}
              />
            </div>
            <span className="text-xs text-gray-500">∞</span>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <svg className="w-4 h-4 text-gray-400" fill="currentColor" viewBox="0 0 24 24">
            <path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z" />
          </svg>
          <input
            type="range"
            min="0"
            max="1"
            step="0.05"
            value={volume}
            onChange={(e) => setVolume(parseFloat(e.target.value))}
            className="w-24 h-1.5 bg-gray-600 rounded-full appearance-none cursor-pointer accent-purple-500"
          />
          <svg className="w-4 h-4 text-gray-400" fill="currentColor" viewBox="0 0 24 24">
            <path d="M11 5L6 9H2v6h4l5 4V5zm-1 11.17l-4-4 4-4v8zM19.07 4.93a10 10 0 0 1 0 14.14L12 19.92 4.93 12.85a10 10 0 0 1 0-14.14L12 4.08l7.07 7.07-7.07 7.07 7.07 7.07-7.07 7.07 7.07 7.07v-8z" />
          </svg>
        </div>
        
        <div className="flex items-center gap-1">
          {[...Array(5)].map((_, i) => (
            <div
              key={i}
              className={`w-1 rounded-full transition-all duration-150 ${
                isPlaying && i < Math.ceil((currentTime % 4) / 4 * 5)
                  ? 'bg-pink-400'
                  : 'bg-gray-600'
              }`}
              style={{ height: `${12 + i * 4}px` }}
            />
          ))}
        </div>
      </div>
    </div>
  );
};

export default AudioPlayer;