import React, { useState } from 'react';
import ComicPage from './ComicPage';
import AudioPlayer from './AudioPlayer';
import VideoPlayer from './VideoPlayer';

interface PanelData {
  image: string;
  title?: string;
  dialogue?: string;
  character?: string;
  onomatopoeia?: string;
}

interface ComicChapter {
  id: number;
  title: string;
  panels: PanelData[];
}

const characterBase = "anime manga style young asian girl with long flowing black hair wearing white ancient chinese hanfu dress red nail polish beautiful delicate facial features consistent character design";

const comicChapters: ComicChapter[] = [
  {
    id: 1,
    title: "第1话：祭天弃子",
    panels: [
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " lying on cold white jade altar with blood from seven orifices holding a broken guqin string desperate painful expression dark dramatic lighting ancient immortal cultivation temple background with torches cinematic composition manga panel style"),
        title: "序幕",
        dialogue: "师...尊...",
        character: "素衣（原主）",
        onomatopoeia: "咳..."
      },
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent("ancient chinese immortal cultivation temple with white jade altar surrounded by disciples in gray robes watching from distance dramatic torch lighting dark atmosphere manga style"),
        title: "妙音阁",
        dialogue: "祭天失败了...",
        character: "弟子甲"
      }
    ]
  },
  {
    id: 2,
    title: "第2话：魂穿苏醒",
    panels: [
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " suddenly waking up on stone steps with confused modern expression eyes wide open disheveled hair body slightly leaning forward ancient cultivation altar background torch light dramatic lighting manga panel style"),
        title: "惊觉",
        dialogue: "等等等等！碰我哪儿呢？！这手...不是我的！",
        character: "素衣（穿越者）",
        onomatopoeia: "啊！"
      },
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " examining her own hands with shocked expression blood on fingers ancient robes unfamiliar surroundings confusion realization manga close-up panel"),
        title: "震惊",
        dialogue: "这...这是什么情况？！",
        character: "素衣"
      }
    ]
  },
  {
    id: 3,
    title: "第3话：揭穿谎言",
    panels: [
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " holding broken guqin with confident smirk standing on ancient altar surrounded by shocked immortal cultivators in gray robes silver sound waves visualization in air dramatic lighting manga panel style"),
        title: "对峙",
        dialogue: "你们搞献祭，连波形对冲的基本原理都不懂？亏你们还玩音乐。",
        character: "素衣",
        onomatopoeia: "铮！"
      },
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent("elderly white-haired sect leader sitting on high platform with angry expression silver beard flowing disciples around him shocked reactions manga panel style"),
        title: "震怒",
        dialogue: "放肆！小小弃徒竟敢亵渎仙音！",
        character: "阁主"
      }
    ]
  },
  {
    id: 4,
    title: "第4话：物理反杀",
    panels: [
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " playing guqin with intense focused expression deflecting silver sound blade attack with counter frequency waves clashing in mid air ancient altar with exploding energy dramatic action scene manga style speed lines"),
        title: "反击",
        dialogue: "频率对上了，抵消。物理课没上过？",
        character: "素衣",
        onomatopoeia: "锵！"
      },
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent("silver sound blade attack being deflected by counter waves energy clash in mid air shockwaves spreading ancient temple shaking manga action panel"),
        title: "对撞",
        dialogue: "这...这不可能！",
        character: "阁主"
      }
    ]
  },
  {
    id: 5,
    title: "第5话：噪音炸场",
    panels: [
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " laughing wildly as guqin shatters into pieces blood on hands red energy shockwave spreading all around immortal cultivators collapsing dramatic apocalyptic scene dark atmosphere manga panel style"),
        title: "爆发",
        dialogue: "听到了吗！这才是真话的声音！",
        character: "素衣",
        onomatopoeia: "轰！"
      },
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent("immortal cultivators falling to their knees clutching their heads in pain energy shockwave from guqin destruction temple crumbling manga dramatic panel"),
        title: "震裂",
        dialogue: "我的道心...碎了...",
        character: "众弟子"
      }
    ]
  },
  {
    id: 6,
    title: "第6话：焚天而去",
    panels: [
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " walking away from ruined temple into morning mist sunrise golden light carrying broken guqin string on wrist hopeful atmosphere peaceful ending beautiful scenery manga panel style"),
        title: "出走",
        dialogue: "飞升通道我给你们炸了，以后都老老实实在地上活着吧。",
        character: "素衣"
      },
      {
        image: "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=" + encodeURIComponent(characterBase + " silhouette against sunrise walking into distance with broken guqin string on wrist hopeful peaceful ending golden light rays breaking through clouds manga final panel"),
        title: "终章",
        dialogue: "原主...日出替你看了。",
        character: "素衣"
      }
    ]
  }
];

const DramaScene: React.FC = () => {
  const [currentChapter, setCurrentChapter] = useState(0);
  const [showVideo, setShowVideo] = useState(false);
  const [showEpisodeVideo, setShowEpisodeVideo] = useState(false);

  const handleNext = () => {
    if (currentChapter < comicChapters.length - 1) {
      setCurrentChapter(currentChapter + 1);
    }
  };

  const handlePrev = () => {
    if (currentChapter > 0) {
      setCurrentChapter(currentChapter - 1);
    }
  };

  const chapter = comicChapters[currentChapter];

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 via-purple-900 to-gray-900 text-white pb-24">
      <div className="container mx-auto px-4 py-8 max-w-6xl">
        <header className="text-center mb-8">
          <div className="inline-block relative">
            <h1 className="text-5xl font-bold bg-gradient-to-r from-pink-400 via-purple-400 to-blue-400 bg-clip-text text-transparent mb-4">
              《焚天琴》
            </h1>
            <div className="absolute -bottom-2 left-0 w-full h-1 bg-gradient-to-r from-pink-500 via-purple-500 to-blue-500 rounded-full" />
          </div>
          <p className="text-gray-400 text-lg mt-4">现代乐手魂穿修仙世界，以科学解构仙法，报复献祭师门</p>
        </header>

        <div className="bg-gray-800/30 backdrop-blur rounded-xl p-4 mb-6">
          <div className="flex items-center justify-center gap-4 flex-wrap">
            {comicChapters.map((ch, index) => (
              <button
                key={ch.id}
                onClick={() => setCurrentChapter(index)}
                className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
                  index === currentChapter
                    ? 'bg-gradient-to-r from-pink-500 to-purple-500 text-white shadow-lg shadow-pink-500/30'
                    : 'bg-gray-700/50 text-gray-300 hover:bg-gray-700'
                }`}
              >
                {ch.title}
              </button>
            ))}
          </div>
        </div>

        <ComicPage
          panels={chapter.panels}
          pageTitle={chapter.title}
          pageNumber={chapter.id}
          totalPages={comicChapters.length}
          onNext={handleNext}
          onPrev={handlePrev}
        />

        <div className="mt-8 bg-gray-800/30 backdrop-blur rounded-xl p-6">
          <h3 className="text-xl font-bold mb-4 text-purple-400">角色介绍</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="flex items-start gap-4">
              <div className="w-16 h-16 rounded-full bg-gradient-to-r from-pink-500 to-red-500 flex items-center justify-center text-2xl font-bold">
                素
              </div>
              <div>
                <h4 className="font-bold text-pink-400 text-lg">素衣</h4>
                <p className="text-sm text-gray-400 mt-1">
                  <span className="text-pink-300">身体：</span>已死的琴修孤女<br />
                  <span className="text-pink-300">灵魂：</span>现代摇滚乐队主唱兼编曲<br />
                  <span className="text-pink-300">能力：</span>精通声学、频率共振、赫兹定律<br />
                  <span className="text-pink-300">性格：</span>不羁、聪明、有仇必报
                </p>
              </div>
            </div>
            <div className="flex items-start gap-4">
              <div className="w-16 h-16 rounded-full bg-gradient-to-r from-gray-500 to-blue-500 flex items-center justify-center text-2xl font-bold">
                阁
              </div>
              <div>
                <h4 className="font-bold text-gray-400 text-lg">阁主</h4>
                <p className="text-sm text-gray-400 mt-1">
                  <span className="text-gray-300">身份：</span>妙音阁阁主<br />
                  <span className="text-gray-300">性格：</span>自私、冷酷、为达目的不择手段<br />
                  <span className="text-gray-300">罪行：</span>将素衣当作"人形避雷针"<br />
                  <span className="text-gray-300">结局：</span>修为尽散，飞升梦碎
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <div className="fixed bottom-24 left-1/2 transform -translate-x-1/2 z-40 flex gap-4">
        <button
          onClick={() => setShowVideo(true)}
          className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-500 hover:to-purple-500 text-white px-6 py-3 rounded-full shadow-lg shadow-blue-500/30 flex items-center gap-2 transition-all hover:scale-105"
        >
          <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
            <path d="M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V4h-4z" />
          </svg>
          <span className="font-medium">播放短视频</span>
        </button>
        <button
          onClick={() => setShowEpisodeVideo(true)}
          className="bg-gradient-to-r from-red-600 to-pink-600 hover:from-red-500 hover:to-pink-500 text-white px-6 py-3 rounded-full shadow-lg shadow-red-500/30 flex items-center gap-2 transition-all hover:scale-105"
        >
          <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 24 24">
            <path d="M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V4h-4z" />
          </svg>
          <span className="font-medium">《焚天琴》第一集</span>
        </button>
      </div>
      
      <AudioPlayer sceneIndex={currentChapter} />
      
      {showVideo && (
        <VideoPlayer 
          videoUrl="/final_video.mp4" 
          onClose={() => setShowVideo(false)}
        />
      )}
      
      {showEpisodeVideo && (
        <VideoPlayer 
          videoUrl="/fentianqin_ep1_final.mp4" 
          onClose={() => setShowEpisodeVideo(false)}
        />
      )}
    </div>
  );
};

export default DramaScene;