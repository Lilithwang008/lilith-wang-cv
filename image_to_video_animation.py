import cv2
import numpy as np
import imageio
import math
import os

def create_lightning_effect(frame, intensity):
    if intensity <= 0:
        return frame
    
    overlay = np.full_like(frame, (200, 220, 255), dtype=np.float32)
    alpha = intensity * 0.35
    frame = cv2.addWeighted(frame.astype(np.float32), 1 - alpha, overlay, alpha, 0)
    
    return np.clip(frame, 0, 255).astype(np.uint8)

def create_clouds_overlayer(height, width, time):
    cloud_layer = np.zeros((height, width), dtype=np.float32)
    
    num_clouds = 5
    for i in range(num_clouds):
        base_x = (time * (5 + i) + i * 200) % (width + 400) - 200
        for blob in range(3):
            blob_x = base_x + blob * 100
            blob_y = 30 + i * 50 + (blob - 1) * 25
            cloud = np.zeros((height, width), dtype=np.float32)
            cv2.ellipse(cloud, (int(blob_x), int(blob_y)), (60, 36), 0, 0, 360, 0.1, -1)
            cloud = cv2.GaussianBlur(cloud, (51, 51), 20)
            cloud_layer += cloud
    
    cloud_layer = np.clip(cloud_layer, 0, 0.3)
    return cloud_layer

def add_rain_effect(frame, time):
    height, width = frame.shape[:2]
    rain_layer = np.zeros((height, width), dtype=np.float32)
    
    for i in range(120):
        drop_x = int((time * 50 + i * 37) % width)
        drop_y = int((time * 100 + i * 53) % height)
        cv2.line(rain_layer, (drop_x, drop_y), (drop_x, drop_y + 10), 0.05, 1)
    
    frame = frame.astype(np.float32)
    frame[:, :, 2] += rain_layer * 0.3
    frame[:, :, 1] += rain_layer * 0.2
    
    return np.clip(frame, 0, 255).astype(np.uint8)

def generate_video_from_image(image_path, output_path, duration=3, fps=24):
    img = cv2.imdecode(np.fromfile(image_path, dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        print(f"Error: Cannot read image {image_path}")
        return None
    
    img_height, img_width = img.shape[:2]
    
    target_width = 1920
    target_height = 1080
    
    scale = max(target_width / img_width, target_height / img_height)
    new_width = int(img_width * scale)
    new_height = int(img_height * scale)
    img = cv2.resize(img, (new_width, new_height))
    
    start_x = (new_width - target_width) // 2
    start_y = (new_height - target_height) // 2
    
    total_frames = duration * fps
    
    writer = imageio.get_writer(
        output_path,
        fps=fps,
        codec='h264',
        quality=9,
        ffmpeg_params=[
            '-profile:v', 'high',
            '-level', '4.0',
            '-preset', 'medium',
            '-movflags', '+faststart',
            '-pix_fmt', 'yuv420p'
        ]
    )
    
    lightning_timer = 0
    lightning_intensity = 0
    
    for frame_idx in range(total_frames):
        time = frame_idx / fps
        progress = frame_idx / total_frames
        
        zoom = 1.0 + progress * 0.12
        shift_y = progress * (new_height - target_height) * 0.2
        
        current_y = start_y + int(shift_y)
        if current_y < 0:
            current_y = 0
        if current_y + target_height > new_height:
            current_y = new_height - target_height
        
        current_x = start_x
        
        frame = img[current_y:current_y+target_height, current_x:current_x+target_width]
        
        lightning_timer += 1
        if lightning_timer > 48 and np.random.random() < 0.08:
            lightning_intensity = 1.0
            lightning_timer = 0
        elif lightning_intensity > 0:
            lightning_intensity *= 0.7
            lightning_intensity = max(0, lightning_intensity)
        
        frame = create_lightning_effect(frame, lightning_intensity)
        
        ambient_flash = 0.95 + lightning_intensity * 0.1
        frame = (frame.astype(np.float32) * ambient_flash).astype(np.uint8)
        
        cloud_layer = create_clouds_overlayer(target_height, target_width, time)
        frame = frame.astype(np.float32)
        frame[:, :, 0] -= cloud_layer * 255 * 0.3
        frame[:, :, 1] -= cloud_layer * 255 * 0.25
        frame[:, :, 2] -= cloud_layer * 255 * 0.2
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        frame = add_rain_effect(frame, time)
        
        blue_tint = np.full_like(frame, (15, 30, 50), dtype=np.float32)
        frame = cv2.addWeighted(frame.astype(np.float32), 0.88, blue_tint, 0.12, 0)
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        dark_mask = np.zeros((target_height, target_width), dtype=np.float32)
        for i in range(target_height):
            dark_mask[i, :] = 0.4 + 0.6 * (i / target_height)
        frame = frame.astype(np.float32)
        frame[:, :, 0] *= dark_mask
        frame[:, :, 1] *= dark_mask
        frame[:, :, 2] *= dark_mask
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
        
        if frame_idx % fps == 0:
            print(f"Progress: {frame_idx // fps}/{duration}s")
    
    writer.close()
    print(f"Video saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    image_path = r"C:\短剧\Photo\jimeng-2026-07-09-6576-深夜妙音阁洗骨池巨型浮空悬崖古风祭坛，盘绕雕花龙纹石柱、八角洗骨池水潭、带血迹石....png"
    output_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/public/final_video.mp4"
    
    generate_video_from_image(image_path, output_path, duration=3, fps=24)