import cv2
import numpy as np
import imageio

input_path = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public/fentianqin_ep1.mp4'
output_path = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public/fentianqin_ep1_compat.mp4'

cap = cv2.VideoCapture(input_path)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

print(f"Input: {width}x{height} @ {fps}fps")

writer = imageio.get_writer(
    output_path,
    fps=fps,
    codec='h264',
    quality=8,
    ffmpeg_params=[
        '-profile:v', 'baseline',
        '-level', '3.0',
        '-preset', 'fast',
        '-movflags', '+faststart',
        '-pix_fmt', 'yuv420p',
        '-c:a', 'aac',
        '-b:a', '128k'
    ]
)

frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    writer.append_data(frame)
    frame_count += 1
    
    if frame_count % 100 == 0:
        print(f"Processed {frame_count} frames...")

cap.release()
writer.close()

print(f"\nRe-encoding complete!")
print(f"Output: {output_path}")
print(f"Total frames: {frame_count}")

import os
size = os.path.getsize(output_path)
print(f"File size: {size / (1024 * 1024):.2f} MB")