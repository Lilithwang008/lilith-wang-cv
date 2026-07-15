import cv2
import numpy as np
import os

def generate_dramatic_video(image_path, output_path, duration=6, fps=24):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Cannot read image {image_path}")
        return None
    
    height, width = img.shape[:2]
    target_width = 1920
    target_height = 1080
    
    scale = max(target_width / width, target_height / height)
    new_width = int(width * scale)
    new_height = int(height * scale)
    img = cv2.resize(img, (new_width, new_height))
    
    start_x = (new_width - target_width) // 2
    start_y = (new_height - target_height) // 2
    
    total_frames = duration * fps
    
    fourcc = cv2.VideoWriter_fourcc(*'H264')
    out = cv2.VideoWriter(output_path, fourcc, fps, (target_width, target_height))
    
    lightning_timer = 0
    lightning_duration = 0
    lightning_intensity = 0
    
    for frame in range(total_frames):
        progress = frame / total_frames
        zoom = 1.0 + progress * 0.15
        shift_y = int(progress * (new_height - target_height) * 0.3)
        
        current_y = start_y + shift_y
        if current_y < 0:
            current_y = 0
        if current_y + target_height > new_height:
            current_y = new_height - target_height
        
        current_x = start_x
        
        frame_img = img[current_y:current_y+target_height, current_x:current_x+target_width]
        
        lightning_timer += 1
        if lightning_timer > 120 and np.random.random() < 0.05:
            lightning_duration = np.random.randint(3, 8)
            lightning_timer = 0
        
        if lightning_duration > 0:
            lightning_intensity = min(1.0, lightning_intensity + 0.3)
            lightning_duration -= 1
        else:
            lightning_intensity = max(0, lightning_intensity - 0.05)
        
        if lightning_intensity > 0:
            overlay = np.full_like(frame_img, (200, 220, 255), dtype=np.uint8)
            alpha = lightning_intensity * 0.4
            frame_img = cv2.addWeighted(frame_img, 1 - alpha, overlay, alpha, 0)
        
        blue_tint = np.full_like(frame_img, (20, 40, 60), dtype=np.uint8)
        frame_img = cv2.addWeighted(frame_img, 0.85, blue_tint, 0.15, 0)
        
        cloud_shift = int(frame * 0.5) % target_width
        
        dark_mask = np.zeros((target_height, target_width), dtype=np.float32)
        for i in range(target_height):
            dark_mask[i, :] = 0.3 + 0.7 * (i / target_height)
        
        frame_img = frame_img.astype(np.float32)
        frame_img[:, :, 0] *= dark_mask
        frame_img[:, :, 1] *= dark_mask
        frame_img[:, :, 2] *= dark_mask
        frame_img = np.clip(frame_img, 0, 255).astype(np.uint8)
        
        out.write(frame_img)
        
        if frame % fps == 0:
            print(f"Progress: {frame // fps}/{duration}s")
    
    out.release()
    print(f"Video saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    image_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/public/comic_scene.png"
    output_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/public/final_video.mp4"
    
    generate_dramatic_video(image_path, output_path, duration=6, fps=24)