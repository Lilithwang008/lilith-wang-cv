import numpy as np
import imageio
import math
import cv2

def create_frame(width, height, frame_idx, total_frames):
    time = frame_idx / 24.0
    progress = frame_idx / total_frames
    
    frame = np.zeros((height, width, 3), dtype=np.float32)
    
    for y in range(height):
        ratio = y / height
        dark_intensity = 0.3 + 0.7 * ratio
        blue_hue = 0.15 + 0.1 * math.sin(time * 0.1)
        purple_hue = 0.1 + 0.05 * math.cos(time * 0.08)
        black_base = 0.1 + ratio * 0.2
        
        frame[y, :, 0] = black_base * dark_intensity
        frame[y, :, 1] = (black_base + purple_hue) * dark_intensity
        frame[y, :, 2] = (black_base + blue_hue) * dark_intensity
    
    moon_x = width - 150
    moon_y = 100
    moon = np.zeros((height, width), dtype=np.float32)
    cv2.circle(moon, (moon_x, moon_y), 30, 0.3, -1)
    moon = cv2.GaussianBlur(moon, (21, 21), 5)
    frame[:, :, 0] += moon * 1.2
    frame[:, :, 1] += moon * 1.1
    frame[:, :, 2] += moon
    
    for i in range(8):
        base_x = (time * (10 + i * 2) + i * 200) % (width + 400) - 200
        for blob in range(3):
            blob_x = base_x + blob * 80
            blob_y = 50 + i * 30 + (blob - 1) * 20
            cloud = np.zeros((height, width), dtype=np.float32)
            cv2.ellipse(cloud, (int(blob_x), int(blob_y)), (40, 24), 0, 0, 360, 0.15, -1)
            cloud = cv2.GaussianBlur(cloud, (41, 41), 15)
            frame[:, :, 0] -= cloud * 0.3
            frame[:, :, 1] -= cloud * 0.2
    
    platform_y = height - 250
    for i in range(5):
        x_pos = width // 2 - 200 + i * 100
        wave_offset = int(math.sin(time * 0.5 + i) * 3)
        pts = np.array([
            [x_pos - 80, platform_y + wave_offset],
            [x_pos - 60, platform_y - 30 + wave_offset],
            [x_pos + 60, platform_y - 30 + wave_offset],
            [x_pos + 80, platform_y + wave_offset]
        ], np.int32)
        cv2.fillPoly(frame, [pts], (0.3, 0.4, 0.6))
    
    char_x = width // 2
    char_y = height - 280
    dress_wave = math.sin(time * 2) * 5
    dress_bottom = np.array([
        [char_x - 40, char_y + 60],
        [char_x - 20 + dress_wave, char_y + 120],
        [char_x + 20 - dress_wave, char_y + 120],
        [char_x + 40, char_y + 60]
    ], np.int32)
    cv2.fillPoly(frame, [dress_bottom], (0.85, 0.9, 0.95))
    
    cv2.circle(frame, (char_x, char_y - 20), 15, (0.92, 0.85, 0.8), -1)
    
    lightning_intensity = 0
    if frame_idx % 120 < 5:
        lightning_intensity = 1.0 - (frame_idx % 120) * 0.2
    
    if lightning_intensity > 0:
        overlay = np.full_like(frame, (0.9, 0.95, 1.0), dtype=np.float32)
        frame = cv2.addWeighted(frame, 1 - lightning_intensity * 0.3, overlay, lightning_intensity * 0.3, 0)
    
    frame = np.clip(frame, 0, 1)
    frame = (frame * 255).astype(np.uint8)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    return frame

def generate_video_imageio(output_path, duration=6, fps=24):
    width = 1920
    height = 1080
    total_frames = duration * fps
    
    writer = imageio.get_writer(
        output_path,
        fps=fps,
        codec='h264',
        quality=8,
        ffmpeg_params=[
            '-profile:v', 'high',
            '-level', '4.0',
            '-preset', 'medium',
            '-movflags', '+faststart',
            '-pix_fmt', 'yuv420p'
        ]
    )
    
    for frame_idx in range(total_frames):
        frame = create_frame(width, height, frame_idx, total_frames)
        writer.append_data(frame)
        
        if frame_idx % fps == 0:
            print(f"Progress: {frame_idx // fps}/{duration}s")
    
    writer.close()
    print(f"Video saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    output_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/public/final_video.mp4"
    generate_video_imageio(output_path, duration=6, fps=24)