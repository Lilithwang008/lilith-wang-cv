import React, { useState, useCallback, useEffect, useRef } from 'react';
import ComicPanel from './ComicPanel';

interface PanelData {
  image: string;
  title?: string;
  dialogue?: string;
  character?: string;
  onomatopoeia?: string;
}

interface ComicPageProps {
  panels: PanelData[];
  pageTitle: string;
  pageNumber: number;
  totalPages: number;
  onNext: () => void;
  onPrev: () => void;
}

const ComicPage: React.FC<ComicPageProps> = ({
  panels,
  pageTitle,
  pageNumber,
  totalPages,
  onNext,
  onPrev
}) => {
  const [activePanel, setActivePanel] = useState(0);
  const [isFlipping, setIsFlipping] = useState(false);
  const [autoPlayEnabled, setAutoPlayEnabled] = useState(true);
  const [audioReadyStates, setAudioReadyStates] = useState<boolean[]>([]);
  const [debugInfo, setDebugInfo] = useState('');

  const panelRefs = useRef<{ [key: number]: HTMLDivElement | null }>({});
  const lastPlayTimeRef = useRef<number>(0);

  const setPanelRef = useCallback((element: HTMLDivElement | null, index: number) => {
    panelRefs.current[index] = element;
  }, []);

  const handleAudioReady = useCallback((index: number) => {
    setAudioReadyStates(prev => {
      const newStates = [...prev];
      newStates[index] = true;
      return newStates;
    });
    setDebugInfo(`面板 ${index + 1} 音频已加载`);
  }, []);

  const handleVoiceComplete = useCallback(() => {
    const now = Date.now();
    const elapsed = now - lastPlayTimeRef.current;
    setDebugInfo(`对话播放完成，耗时 ${elapsed}ms`);
    
    if (autoPlayEnabled && activePanel < panels.length - 1) {
      setTimeout(() => {
        setActivePanel(prev => {
          setDebugInfo(`切换到面板 ${prev + 2}`);
          return prev + 1;
        });
      }, 500);
    }
  }, [autoPlayEnabled, activePanel, panels.length]);

  const handleNext = () => {
    setIsFlipping(true);
    setTimeout(() => {
      onNext();
      setIsFlipping(false);
      setActivePanel(0);
      setAudioReadyStates([]);
      setDebugInfo('切换到下一话');
    }, 300);
  };

  const handlePrev = () => {
    setIsFlipping(true);
    setTimeout(() => {
      onPrev();
      setIsFlipping(false);
      setActivePanel(0);
      setAudioReadyStates([]);
      setDebugInfo('切换到上一话');
    }, 300);
  };

  useEffect(() => {
    setActivePanel(0);
    setAudioReadyStates([]);
    setDebugInfo(`第 ${pageNumber} 话开始`);
  }, [pageNumber]);

  useEffect(() => {
    if (autoPlayEnabled) {
      lastPlayTimeRef.current = Date.now();
      setDebugInfo(`开始播放面板 ${activePanel + 1}`);
    }
  }, [activePanel, autoPlayEnabled]);

  return (
    <div className={`transition-all duration-300 ${isFlipping ? 'opacity-0 scale-95' : 'opacity-100 scale-100'}`}>
      <div className="mb-6 text-center">
        <h2 className="text-3xl font-bold bg-gradient-to-r from-pink-400 via-purple-400 to-blue-400 bg-clip-text text-transparent mb-2">
          {pageTitle}
        </h2>
        <div className="flex items-center justify-center gap-4 text-gray-400">
          <button
            onClick={handlePrev}
            disabled={pageNumber === 1}
            className="p-2 rounded-lg hover:bg-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
          </button>
          <span className="text-lg">第 {pageNumber} / {totalPages} 话</span>
          <button
            onClick={handleNext}
            disabled={pageNumber === totalPages}
            className="p-2 rounded-lg hover:bg-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>
        
        <div className="flex items-center justify-center gap-4 mt-4">
          <span className="text-sm text-gray-500">自动播放：</span>
          <button
            onClick={() => setAutoPlayEnabled(!autoPlayEnabled)}
            className={`relative w-12 h-6 rounded-full transition-colors ${
              autoPlayEnabled ? 'bg-purple-600' : 'bg-gray-600'
            }`}
          >
            <div
              className={`absolute top-1 w-4 h-4 bg-white rounded-full transition-transform ${
                autoPlayEnabled ? 'translate-x-7' : 'translate-x-1'
              }`}
            />
          </button>
          <span className="text-sm text-gray-400">
            {autoPlayEnabled ? '开启' : '关闭'}
          </span>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {panels.map((panel, index) => (
          <div key={index} ref={(el) => setPanelRef(el, index)}>
            <ComicPanel
              image={panel.image}
              title={panel.title}
              dialogue={panel.dialogue}
              character={panel.character}
              onomatopoeia={panel.onomatopoeia}
              layout={panels.length === 1 ? 'single' : (index % 2 === 0 ? 'left' : 'right')}
              isActive={activePanel === index}
              autoPlay={autoPlayEnabled && activePanel === index}
              onVoiceComplete={activePanel === index ? handleVoiceComplete : undefined}
              onAudioReady={() => handleAudioReady(index)}
            />
          </div>
        ))}
      </div>

      <div className="mt-6 flex justify-center gap-2">
        {panels.map((_, index) => (
          <button
            key={index}
            onClick={() => {
              setActivePanel(index);
              setDebugInfo(`手动切换到面板 ${index + 1}`);
            }}
            className={`w-3 h-3 rounded-full transition-all ${
              activePanel === index
                ? 'bg-pink-500 scale-125'
                : audioReadyStates[index]
                ? 'bg-green-500'
                : 'bg-gray-600 hover:bg-gray-500'
            }`}
          />
        ))}
      </div>
      
      <div className="mt-4 text-center">
        <p className="text-xs text-gray-500">
          当前面板: {activePanel + 1} / {panels.length} | 
          {autoPlayEnabled && activePanel === panels.length - 1 ? '本话已完成' : ''}
        </p>
        <p className="text-xs text-gray-600 mt-1">{debugInfo}</p>
      </div>
    </div>
  );
};

export default ComicPage;