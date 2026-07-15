import React, { useState, useCallback, useRef, useEffect } from 'react';

interface VoicePlayerProps {
  text: string;
  character: string;
  autoPlay?: boolean;
  onComplete?: () => void;
  isActive?: boolean;
  onAudioReady?: () => void;
}

const VOICE_MAP: Record<string, string> = {
  '素衣': 'EXAVITQu4vr4xnSDxMaL',
  '素衣（穿越者）': 'EXAVITQu4vr4xnSDxMaL',
  '素衣（原主）': 'EXAVITQu4vr4xnSDxMaL',
  '阁主': 'onwK4e9ZLuTAKqWW03F9',
  '弟子甲': 'JBFqnCBsd6RMkjVDRZzb',
  '众弟子': 'JBFqnCBsd6RMkjVDRZzb'
};

const VoicePlayer: React.FC<VoicePlayerProps> = ({ text, character, autoPlay = false, onComplete, isActive = false, onAudioReady }) => {
  const [isPlaying, setIsPlaying] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [isReady, setIsReady] = useState(false);
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const audioUrlRef = useRef<string>('');
  const abortRef = useRef<AbortController | null>(null);

  const clearAudio = useCallback(() => {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current.src = '';
    }
    if (abortRef.current) {
      abortRef.current.abort();
      abortRef.current = null;
    }
    setIsPlaying(false);
    setIsLoading(false);
    setIsReady(false);
  }, []);

  useEffect(() => {
    if (!isActive) {
      clearAudio();
    }
  }, [isActive, clearAudio]);

  const preloadAudio = useCallback(async () => {
    if (isReady || isLoading) return;
    
    setIsLoading(true);
    abortRef.current = new AbortController();
    
    const apiKey = process.env.ELEVENLABS_API_KEY;
    
    if (apiKey) {
      try {
        const voiceId = VOICE_MAP[character] || 'EXAVITQu4vr4xnSDxMaL';
        const response = await fetch(
          `https://api.elevenlabs.io/v1/text-to-speech/${voiceId}`,
          {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'xi-api-key': apiKey
            },
            body: JSON.stringify({
              text: text,
              model_id: 'eleven_multilingual_v2',
              voice_settings: {
                stability: 0.5,
                similarity_boost: 0.75,
                style: 0.3,
                speed: 0.9
              }
            }),
            signal: abortRef.current.signal
          }
        );

        if (response.ok) {
          const blob = await response.blob();
          audioUrlRef.current = URL.createObjectURL(blob);
          setIsReady(true);
          setIsLoading(false);
          onAudioReady?.();
        } else {
          setIsReady(true);
          setIsLoading(false);
        }
      } catch {
        setIsReady(true);
        setIsLoading(false);
      }
    } else {
      setIsReady(true);
      setIsLoading(false);
    }
  }, [text, character, isReady, isLoading, onAudioReady]);

  const playWithWebSpeech = useCallback((textToSpeak: string) => {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      
      const utterance = new SpeechSynthesisUtterance(textToSpeak);
      utterance.lang = 'zh-CN';
      utterance.rate = 0.9;
      utterance.pitch = character.includes('素衣') ? 1.1 : 0.9;
      utterance.volume = 0.9;
      
      utterance.onstart = () => {
        setIsPlaying(true);
      };
      
      utterance.onend = () => {
        setIsPlaying(false);
        onComplete?.();
      };
      
      utterance.onerror = () => {
        setIsPlaying(false);
        onComplete?.();
      };
      
      window.speechSynthesis.speak(utterance);
    } else {
      setIsPlaying(false);
      onComplete?.();
    }
  }, [character, onComplete]);

  const handlePlay = useCallback(() => {
    if (isPlaying) {
      clearAudio();
      return;
    }

    if (audioUrlRef.current && audioRef.current) {
      audioRef.current.src = audioUrlRef.current;
      audioRef.current.play().then(() => {
        setIsPlaying(true);
      }).catch(() => {
        playWithWebSpeech(text);
      });
    } else {
      playWithWebSpeech(text);
    }
  }, [isPlaying, clearAudio, text, playWithWebSpeech]);

  const handleAudioEnd = useCallback(() => {
    setIsPlaying(false);
    onComplete?.();
  }, [onComplete]);

  useEffect(() => {
    if (isActive && !isReady && !isLoading) {
      preloadAudio();
    }
  }, [isActive, isReady, isLoading, preloadAudio]);

  useEffect(() => {
    if (autoPlay && isActive && isReady && !isPlaying && !isLoading) {
      handlePlay();
    }
  }, [autoPlay, isActive, isReady, isPlaying, isLoading, handlePlay]);

  return (
    <div className="flex items-center gap-2">
      <audio
        ref={audioRef}
        onEnded={handleAudioEnd}
        onError={handleAudioEnd}
      />
      <button
        onClick={handlePlay}
        disabled={isLoading && !isReady}
        className={`flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-medium transition-all ${
          isPlaying
            ? 'bg-red-500/20 text-red-400 border border-red-500/30'
            : isLoading && !isReady
            ? 'bg-gray-700 text-gray-400 cursor-not-allowed'
            : 'bg-purple-500/20 text-purple-400 border border-purple-500/30 hover:bg-purple-500/30'
        }`}
      >
        {isLoading && !isReady ? (
          <>
            <svg className="w-3 h-3 animate-spin" fill="none" viewBox="0 0 24 24">
              <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
              <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
            </svg>
            加载中...
          </>
        ) : isPlaying ? (
          <>
            <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 24 24">
              <path d="M6 4h4v16H6V4zm8 0h4v16h-4V4z" />
            </svg>
            停止
          </>
        ) : (
          <>
            <svg className="w-3 h-3" fill="currentColor" viewBox="0 0 24 24">
              <path d="M8 5v14l11-7z" />
            </svg>
            {autoPlay ? '重播' : '播放'}
          </>
        )}
      </button>
      {isPlaying && (
        <span className="text-xs text-purple-400 animate-pulse">正在播放...</span>
      )}
      {isLoading && !isReady && (
        <span className="text-xs text-gray-500">加载音频中...</span>
      )}
    </div>
  );
};

export default VoicePlayer;