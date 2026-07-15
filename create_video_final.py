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
        dark_intensity = 0.35 + 0.65 * ratio
        blue_hue = 0.25 + 0.2 * math.sin(time * 0.1)
        purple_hue = 0.15 + 0.1 * math.cos(time * 0.08)
        black_base = 0.1 + ratio * 0.2
        
        frame[y, :, 0] = black_base * dark_intensity
        frame[y, :, 1] = (black_base + purple_hue * 0.6) * dark_intensity
        frame[y, :, 2] = (black_base + blue_hue) * dark_intensity
    
    moon_x = width - 180
    moon_y = 120
    moon = np.zeros((height, width), dtype=np.float32)
    cv2.circle(moon, (moon_x, moon_y), 40, 0.25, -1)
    moon = cv2.GaussianBlur(moon, (25, 25), 8)
    frame[:, :, 0] += moon * 0.5
    frame[:, :, 1] += moon * 0.8
    frame[:, :, 2] += moon * 1.2
    
    for i in range(6):
        base_x = (time * (8 + i * 1.5) + i * 250) % (width + 500) - 250
        for blob in range(4):
            blob_x = base_x + blob * 70
            blob_y = 80 + i * 40 + (blob - 2) * 15
            cloud = np.zeros((height, width), dtype=np.float32)
            cv2.ellipse(cloud, (int(blob_x), int(blob_y)), (50, 30), 0, 0, 360, 0.12, -1)
            cloud = cv2.GaussianBlur(cloud, (51, 51), 20)
            frame[:, :, 0] -= cloud * 0.4
            frame[:, :, 1] -= cloud * 0.3
            frame[:, :, 2] -= cloud * 0.2
    
    platform_y = height - 180
    for i in range(5):
        x_pos = width // 2 - 250 + i * 125
        wave_offset = int(math.sin(time * 0.4 + i) * 4)
        pts = np.array([
            [x_pos - 60, platform_y + wave_offset],
            [x_pos - 45, platform_y - 25 + wave_offset],
            [x_pos + 45, platform_y - 25 + wave_offset],
            [x_pos + 60, platform_y + wave_offset]
        ], np.int32)
        cv2.fillPoly(frame, [pts], (0.25, 0.35, 0.55))
    
    mist = np.zeros((height, width), dtype=np.float32)
    cv2.ellipse(mist, (width // 2, platform_y + 60), (300, 50), 0, 0, 360, 0.1, -1)
    mist = cv2.GaussianBlur(mist, (61, 61), 25)
    frame[:, :, 1] += mist * 0.3
    frame[:, :, 2] += mist * 0.5
    
    sect_leader_x = width // 2
    sect_leader_y = height - 300
    leader_sway = math.sin(time * 0.25) * 2
    
    robe_top = np.array([
        [sect_leader_x - 30, sect_leader_y + leader_sway],
        [sect_leader_x - 18, sect_leader_y - 50 + leader_sway],
        [sect_leader_x + 18, sect_leader_y - 50 + leader_sway],
        [sect_leader_x + 30, sect_leader_y + leader_sway]
    ], np.int32)
    cv2.fillPoly(frame, [robe_top], (0.35, 0.4, 0.5))
    
    robe_wave = math.sin(time * 0.6) * 4
    robe_bottom = np.array([
        [sect_leader_x - 30, sect_leader_y + leader_sway],
        [sect_leader_x - 50 + robe_wave, sect_leader_y + 60 + leader_sway],
        [sect_leader_x + 50 + robe_wave, sect_leader_y + 60 + leader_sway],
        [sect_leader_x + 30, sect_leader_y + leader_sway]
    ], np.int32)
    cv2.fillPoly(frame, [robe_bottom], (0.3, 0.35, 0.45))
    
    cv2.circle(frame, (sect_leader_x, int(sect_leader_y - 55 + leader_sway)), 12, (0.85, 0.8, 0.7), -1)
    
    char_x = width // 2
    char_y = height - 220
    dress_wave = math.sin(time * 1.8) * 6
    dress_wave2 = math.sin(time * 1.3 + 2) * 4
    
    dress_bottom = np.array([
        [char_x - 50, char_y + 50],
        [char_x - 25 + dress_wave, char_y + 130],
        [char_x + 25 + dress_wave2, char_y + 130],
        [char_x + 50, char_y + 50]
    ], np.int32)
    cv2.fillPoly(frame, [dress_bottom], (0.82, 0.86, 0.92))
    
    dress_top = np.array([
        [char_x - 30, char_y],
        [char_x - 15, char_y + 50],
        [char_x + 15, char_y + 50],
        [char_x + 30, char_y]
    ], np.int32)
    cv2.fillPoly(frame, [dress_top], (0.88, 0.91, 0.96))
    
    left_sleeve = np.array([
        [char_x - 30, char_y],
        [char_x - 55 + dress_wave, char_y + 35],
        [char_x - 50 + dress_wave2, char_y + 70],
        [char_x - 25, char_y + 25]
    ], np.int32)
    cv2.fillPoly(frame, [left_sleeve], (0.85, 0.88, 0.94))
    
    right_sleeve = np.array([
        [char_x + 30, char_y],
        [char_x + 55 + dress_wave2, char_y + 35],
        [char_x + 50 + dress_wave, char_y + 70],
        [char_x + 25, char_y + 25]
    ], np.int32)
    cv2.fillPoly(frame, [right_sleeve], (0.85, 0.88, 0.94))
    
    cv2.circle(frame, (char_x, char_y - 25), 18, (0.9, 0.84, 0.78), -1)
    
    hair_wave = math.sin(time * 1.1) * 4
    hair_left = np.array([
        [char_x - 15, char_y - 45],
        [char_x - 40 + hair_wave, char_y - 65],
        [char_x - 45 + hair_wave, char_y - 30],
        [char_x - 15, char_y - 35]
    ], np.int32)
    cv2.fillPoly(frame, [hair_left], (0.12, 0.1, 0.08))
    
    hair_right = np.array([
        [char_x + 15, char_y - 45],
        [char_x + 40 + hair_wave, char_y - 65],
        [char_x + 45 + hair_wave, char_y - 30],
        [char_x + 15, char_y - 35]
    ], np.int32)
    cv2.fillPoly(frame, [hair_right], (0.12, 0.1, 0.08))
    
    hair_back = np.array([
        [char_x - 12, char_y - 35],
        [char_x, char_y - 75 + hair_wave],
        [char_x + 12, char_y - 35]
    ], np.int32)
    cv2.fillPoly(frame, [hair_back], (0.1, 0.08, 0.06))
    
    positions = [
        (width // 2 - 200, height - 240),
        (width // 2 - 140, height - 250),
        (width // 2 + 140, height - 250),
        (width // 2 + 200, height - 240)
    ]
    
    for idx, (x, y) in enumerate(positions):
        sway = math.sin(time * 0.7 + idx) * 2
        
        body = np.array([
            [x - 10, y + sway],
            [x - 6, y - 30 + sway],
            [x + 6, y - 30 + sway],
            [x + 10, y + sway]
        ], np.int32)
        cv2.fillPoly(frame, [body], (0.35, 0.4, 0.5))
        
        cv2.circle(frame, (x, int(y - 35 + sway)), 7, (0.45, 0.45, 0.5), -1)
        
        robe_wave_f = math.sin(time * 1.2 + idx) * 3
        robe = np.array([
            [x - 10, y + sway],
            [x - 18 + robe_wave_f, y + 20 + sway],
            [x + 18 + robe_wave_f, y + 20 + sway],
            [x + 10, y + sway]
        ], np.int32)
        cv2.fillPoly(frame, [robe], (0.3, 0.35, 0.45))
    
    lightning_intensity = 0
    if frame_idx % 80 < 6:
        lightning_intensity = 1.0 - (frame_idx % 80) * 0.15
    
    if lightning_intensity > 0:
        overlay = np.full_like(frame, (0.85, 0.9, 1.0), dtype=np.float32)
        frame = cv2.addWeighted(frame, 1 - lightning_intensity * 0.45, overlay, lightning_intensity * 0.45, 0)
        
        np.random.seed(frame_idx)
        num_bolts = np.random.randint(2, 4)
        for _ in range(num_bolts):
            start_x = np.random.randint(150, width - 150)
            start_y = np.random.randint(0, height // 4)
            end_y = np.random.randint(height // 2, height * 4 // 5)
            
            x, y = start_x, start_y
            prev_x, prev_y = x, y
            while y < end_y:
                dx = np.random.randint(-30, 30)
                dy = np.random.randint(15, 40)
                x = np.clip(x + dx, 0, width - 1)
                y = min(y + dy, end_y)
                
                lightning_line = np.zeros((height, width), dtype=np.float32)
                cv2.line(lightning_line, (prev_x, prev_y), (x, y), lightning_intensity * 0.9, 3)
                lightning_line = cv2.GaussianBlur(lightning_line, (3, 3), 0)
                frame[:, :, 0] += lightning_line * 0.4
                frame[:, :, 1] += lightning_line * 0.7
                frame[:, :, 2] += lightning_line * 1.3
                
                prev_x, prev_y = x, y
    
    rain_layer = np.zeros(frame.shape[:2], dtype=np.float32)
    for i in range(150):
        drop_x = int((time * 60 + i * 43) % width)
        drop_y = int((time * 120 + i * 59) % height)
        cv2.line(rain_layer, (drop_x, drop_y), (drop_x, drop_y + 12), 0.06, 1)
    
    frame[:, :, 2] += rain_layer * 0.4
    frame[:, :, 1] += rain_layer * 0.2
    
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
        quality=9,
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