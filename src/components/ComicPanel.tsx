import React from 'react';
import VoicePlayer from './VoicePlayer';

interface ComicPanelProps {
  image: string;
  title?: string;
  dialogue?: string;
  character?: string;
  onomatopoeia?: string;
  layout?: 'single' | 'left' | 'right' | 'top' | 'bottom';
  isActive?: boolean;
  autoPlay?: boolean;
  onVoiceComplete?: () => void;
  onAudioReady?: () => void;
}

const ComicPanel: React.FC<ComicPanelProps> = ({
  image,
  title,
  dialogue,
  character,
  onomatopoeia,
  layout = 'single',
  isActive = false,
  autoPlay = false,
  onVoiceComplete,
  onAudioReady
}) => {
  const layoutClasses = {
    single: 'col-span-1 md:col-span-2',
    left: 'col-span-1',
    right: 'col-span-1',
    top: 'col-span-1',
    bottom: 'col-span-1'
  };

  return (
    <div
      className={`${layoutClasses[layout]} relative group overflow-hidden rounded-xl border-2 transition-all duration-300 ${
        isActive 
          ? 'border-pink-500 shadow-lg shadow-pink-500/30 ring-2 ring-pink-500 ring-offset-2 ring-offset-gray-900' 
          : 'border-gray-700 bg-gray-800 shadow-lg hover:border-pink-500 hover:shadow-pink-500/20'
      }`}
    >
      <div className="relative aspect-video overflow-hidden">
        <img
          src={image}
          alt={title}
          className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
        />
        
        <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
        
        {title && (
          <div className="absolute top-2 left-2 bg-black/70 backdrop-blur px-2 py-1 rounded text-xs font-bold text-pink-400">
            {title}
          </div>
        )}
        
        {onomatopoeia && (
          <div className="absolute top-4 right-4 text-4xl font-black text-yellow-400 drop-shadow-lg transform -rotate-12 animate-pulse">
            {onomatopoeia}
          </div>
        )}
        
        {dialogue && (
          <div className="absolute bottom-2 left-2 right-2">
            <div className="relative bg-white/95 backdrop-blur rounded-lg px-3 py-2 shadow-xl">
              <div className="absolute -bottom-2 left-4 w-4 h-4 bg-white/95 transform rotate-45" />
              <div className="flex items-start justify-between gap-2">
                <div className="flex-1">
                  {character && (
                    <div className="text-xs font-bold text-pink-600 mb-1">{character}</div>
                  )}
                  <p className="text-sm text-gray-800 italic">{dialogue}</p>
                </div>
              </div>
              <div className="mt-2 pt-2 border-t border-gray-200">
                <VoicePlayer 
                  text={dialogue} 
                  character={character || '未知'} 
                  autoPlay={autoPlay}
                  isActive={isActive}
                  onComplete={onVoiceComplete}
                  onAudioReady={onAudioReady}
                />
              </div>
            </div>
          </div>
        )}
        
        <div className="absolute top-0 left-0 w-full h-full pointer-events-none">
          <svg className="w-full h-full opacity-30" viewBox="0 0 100 100" preserveAspectRatio="none">
            <defs>
              <linearGradient id="speedLine" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stopColor="white" stopOpacity="0" />
                <stop offset="50%" stopColor="white" stopOpacity="0.5" />
                <stop offset="100%" stopColor="white" stopOpacity="0" />
              </linearGradient>
            </defs>
            <line x1="10" y1="30" x2="90" y2="30" stroke="url(#speedLine)" strokeWidth="2" />
            <line x1="10" y1="50" x2="90" y2="50" stroke="url(#speedLine)" strokeWidth="1.5" />
            <line x1="10" y1="70" x2="90" y2="70" stroke="url(#speedLine)" strokeWidth="1" />
          </svg>
        </div>
        
        <div className="absolute bottom-0 right-0 w-8 h-8 bg-pink-500/80 flex items-center justify-center">
          <svg className="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
      </div>
    </div>
  );
};

export default ComicPanel;