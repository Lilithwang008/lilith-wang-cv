import cv2
import numpy as np
import os

FOOTAGE_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage'
OUTPUT_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public'
FINAL_OUTPUT = f'{OUTPUT_DIR}/fentianqin_ep1_final.mp4'

WIDTH = 1920
HEIGHT = 1080
FPS = 24

shots = [
    {'file': 'shot_01.mp4', 'duration': 3},
    {'file': 'shot_02.mp4', 'duration': 4},
    {'file': 'shot_03.mp4', 'duration': 2},
    {'file': 'shot_04.mp4', 'duration': 3},
    {'file': 'shot_05.mp4', 'duration': 4},
    {'file': 'shot_06.mp4', 'duration': 3},
    {'file': 'shot_07.mp4', 'duration': 3},
    {'file': 'shot_08.mp4', 'duration': 4},
    {'file': 'shot_09.mp4', 'duration': 5},
    {'file': 'shot_10.mp4', 'duration': 3},
]

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(FINAL_OUTPUT, fourcc, FPS, (WIDTH, HEIGHT))

all_frames = []

for shot in shots:
    shot_path = f'{FOOTAGE_DIR}/{shot["file"]}'
    print(f"Reading: {shot['file']}")
    
    cap = cv2.VideoCapture(shot_path)
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        if frame.shape[0] != HEIGHT or frame.shape[1] != WIDTH:
            frame = cv2.resize(frame, (WIDTH, HEIGHT))
        
        all_frames.append(frame)
    
    cap.release()

print(f"\nTotal frames: {len(all_frames)}")

for i, frame in enumerate(all_frames):
    out.write(frame)
    if (i + 1) % 100 == 0:
        print(f"Written {i + 1}/{len(all_frames)} frames...")

out.release()

print(f"\nVideo saved to: {FINAL_OUTPUT}")

size = os.path.getsize(FINAL_OUTPUT)
print(f"File size: {size / (1024 * 1024):.2f} MB")

cap = cv2.VideoCapture(FINAL_OUTPUT)
print(f"Video info: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}x{int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))} @ {cap.get(cv2.CAP_PROP_FPS)}fps")
cap.release()