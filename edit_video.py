import cv2
import numpy as np
import imageio
import os

FOOTAGE_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage'
OUTPUT_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public'
FINAL_OUTPUT = f'{OUTPUT_DIR}/fentianqin_ep1.mp4'

WIDTH = 1920
HEIGHT = 1088
FPS = 24

shots = [
    {'file': 'shot_01.mp4', 'duration': 3, 'transition': 'fade'},
    {'file': 'shot_02.mp4', 'duration': 4, 'transition': 'cut'},
    {'file': 'shot_03.mp4', 'duration': 2, 'transition': 'cut'},
    {'file': 'shot_04.mp4', 'duration': 3, 'transition': 'cut'},
    {'file': 'shot_05.mp4', 'duration': 4, 'transition': 'cut'},
    {'file': 'shot_06.mp4', 'duration': 3, 'transition': 'cut'},
    {'file': 'shot_07.mp4', 'duration': 3, 'transition': 'cut'},
    {'file': 'shot_08.mp4', 'duration': 4, 'transition': 'cut'},
    {'file': 'shot_09.mp4', 'duration': 5, 'transition': 'cut'},
    {'file': 'shot_10.mp4', 'duration': 3, 'transition': 'none'},
]

def read_video(path):
    cap = cv2.VideoCapture(path)
    frames = []
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()
    return frames

def fade_transition(frame1, frame2, progress):
    frame1 = frame1.astype(np.float32)
    frame2 = frame2.astype(np.float32)
    return np.clip(frame1 * (1 - progress) + frame2 * progress, 0, 255).astype(np.uint8)

def main():
    all_frames = []
    
    for shot in shots:
        shot_path = f'{FOOTAGE_DIR}/{shot["file"]}'
        print(f"Reading: {shot['file']}")
        
        frames = read_video(shot_path)
        
        if len(frames) > shot['duration'] * FPS:
            frames = frames[:shot['duration'] * FPS]
        
        all_frames.extend(frames)
    
    print(f"\nTotal frames: {len(all_frames)}")
    print(f"Total duration: {len(all_frames) / FPS:.2f} seconds")
    
    writer = imageio.get_writer(
        FINAL_OUTPUT,
        fps=FPS,
        codec='h264',
        ffmpeg_params=[
            '-profile:v', 'high',
            '-level', '4.0',
            '-preset', 'medium',
            '-movflags', '+faststart',
            '-pix_fmt', 'yuv420p'
        ]
    )
    
    for i, frame in enumerate(all_frames):
        if frame.shape[0] != HEIGHT or frame.shape[1] != WIDTH:
            frame = cv2.resize(frame, (WIDTH, HEIGHT))
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
        
        if (i + 1) % (FPS * 10) == 0:
            print(f"Progress: {i + 1}/{len(all_frames)} frames")
    
    writer.close()
    print(f"\nFinal video saved to: {FINAL_OUTPUT}")
    
    print("\nAdding audio track...")
    import subprocess
    
    voiceover_dir = f'{FOOTAGE_DIR}/voiceover'
    
    if os.path.exists(f'{voiceover_dir}/gezhu.mp3') and os.path.exists(f'{voiceover_dir}/suyi.mp3'):
        cmd = f'ffmpeg -i "{FINAL_OUTPUT}" -i "{voiceover_dir}/gezhu.mp3" -i "{voiceover_dir}/suyi.mp3" ' \
              f'-filter_complex "[1:a]adelay=36000|36000[a1]; [2:a]adelay=54000|54000[a2]; ' \
              f'[0:a][a1][a2]amix=inputs=3:duration=first" ' \
              f'-c:v copy -c:a aac -b:a 192k "{OUTPUT_DIR}/fentianqin_ep1_with_audio.mp4" -y'
        subprocess.run(cmd, shell=True, capture_output=True)
        print("Audio added successfully!")
    else:
        print("No voiceover files found, skipping audio addition.")
    
    print("\n=== 《焚天琴》第一集制作完成 ===")

if __name__ == "__main__":
    main()