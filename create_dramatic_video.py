import cv2
import numpy as np
import math

def create_gradient_sky(height, width, time):
    sky = np.zeros((height, width, 3), dtype=np.float32)
    
    for y in range(height):
        ratio = y / height
        dark_intensity = 0.3 + 0.7 * ratio
        
        blue_hue = 0.15 + 0.1 * math.sin(time * 0.1)
        purple_hue = 0.1 + 0.05 * math.cos(time * 0.08)
        black_base = 0.1 + ratio * 0.2
        
        sky[y, :, 0] = black_base * dark_intensity
        sky[y, :, 1] = (black_base + purple_hue) * dark_intensity
        sky[y, :, 2] = (black_base + blue_hue) * dark_intensity
    
    return sky

def draw_lightning(frame, lightning_intensity, seed):
    if lightning_intensity <= 0:
        return frame
    
    np.random.seed(seed)
    frame_copy = frame.copy()
    
    num_bolts = np.random.randint(1, 4)
    
    for _ in range(num_bolts):
        start_x = np.random.randint(100, frame.shape[1] - 100)
        start_y = np.random.randint(0, frame.shape[0] // 3)
        end_y = np.random.randint(frame.shape[0] // 2, frame.shape[0] * 3 // 4)
        
        x, y = start_x, start_y
        points = [(x, y)]
        
        while y < end_y:
            dx = np.random.randint(-30, 30)
            dy = np.random.randint(15, 40)
            x = np.clip(x + dx, 0, frame.shape[1] - 1)
            y = min(y + dy, end_y)
            points.append((x, y))
        
        for i in range(len(points) - 1):
            thickness = max(1, int(lightning_intensity * (3 - i * 0.3)))
            cv2.line(frame_copy, points[i], points[i+1], (0.9, 0.95, 1.0), thickness)
        
        glow_radius = int(lightning_intensity * 50)
        for point in points:
            glow = np.zeros(frame.shape[:2], dtype=np.float32)
            cv2.circle(glow, point, glow_radius, lightning_intensity * 0.3, -1)
            glow = cv2.GaussianBlur(glow, (31, 31), 0)
            frame_copy[:, :, 0] += glow
            frame_copy[:, :, 1] += glow
            frame_copy[:, :, 2] += glow * 1.2
    
    frame_copy = np.clip(frame_copy, 0, 1)
    return frame_copy

def draw_clouds(frame, time):
    height, width = frame.shape[:2]
    cloud_layer = np.zeros((height, width), dtype=np.float32)
    
    num_clouds = 8
    for i in range(num_clouds):
        base_x = (time * (10 + i * 2) + i * 200) % (width + 400) - 200
        base_y = 50 + i * 30
        
        for blob in range(3):
            blob_x = base_x + blob * 80
            blob_y = base_y + (blob - 1) * 20
            blob_radius = 40 + np.sin(time * 0.05 + i) * 10
            
            cloud = np.zeros((height, width), dtype=np.float32)
            cv2.ellipse(cloud, (int(blob_x), int(blob_y)), 
                       (int(blob_radius), int(blob_radius * 0.6)), 0, 0, 360, 0.15, -1)
            cloud = cv2.GaussianBlur(cloud, (41, 41), 15)
            cloud_layer += cloud
    
    cloud_layer = np.clip(cloud_layer, 0, 0.4)
    
    frame[:, :, 0] -= cloud_layer * 0.3
    frame[:, :, 1] -= cloud_layer * 0.2
    frame[:, :, 2] -= cloud_layer * 0.1
    
    return np.clip(frame, 0, 1)

def draw_moon(frame, time):
    height, width = frame.shape[:2]
    moon_x = width - 150
    moon_y = 100
    moon_radius = 30
    
    moon = np.zeros((height, width), dtype=np.float32)
    cv2.circle(moon, (moon_x, moon_y), moon_radius, 0.3, -1)
    
    crater_offset = int(math.sin(time * 0.1) * 5)
    cv2.circle(moon, (moon_x - 8 + crater_offset, moon_y - 5), 5, 0.15, -1)
    cv2.circle(moon, (moon_x + 10, moon_y + 8), 3, 0.15, -1)
    
    moon = cv2.GaussianBlur(moon, (21, 21), 5)
    moon = np.clip(moon, 0, 0.3)
    
    frame[:, :, 0] += moon * 1.2
    frame[:, :, 1] += moon * 1.1
    frame[:, :, 2] += moon
    
    return np.clip(frame, 0, 1)

def draw_cloud_platform(frame, time):
    height, width = frame.shape[:2]
    platform_y = height - 250
    
    platform = np.zeros((height, width, 3), dtype=np.float32)
    
    for i in range(5):
        x_pos = width // 2 - 200 + i * 100
        wave_offset = int(math.sin(time * 0.5 + i) * 3)
        
        pts = np.array([
            [x_pos - 80, platform_y + wave_offset],
            [x_pos - 60, platform_y - 30 + wave_offset],
            [x_pos + 60, platform_y - 30 + wave_offset],
            [x_pos + 80, platform_y + wave_offset]
        ], np.float32)
        
        cv2.fillPoly(platform, [pts.astype(np.int32)], (0.3, 0.4, 0.6))
        
        glow = np.zeros((height, width), dtype=np.float32)
        cv2.ellipse(glow, (x_pos, platform_y + 20), (80, 15), 0, 0, 360, 0.15, -1)
        glow = cv2.GaussianBlur(glow, (21, 21), 5)
        platform[:, :, 2] += glow
    
    frame = cv2.addWeighted(frame, 1, platform, 1, 0)
    
    mist = np.zeros((height, width), dtype=np.float32)
    cv2.ellipse(mist, (width // 2, platform_y + 50), (200, 30), 0, 0, 360, 0.1, -1)
    mist = cv2.GaussianBlur(mist, (41, 41), 15)
    frame[:, :, 1] += mist * 0.5
    frame[:, :, 2] += mist * 0.8
    
    return np.clip(frame, 0, 1)

def draw_female_character(frame, time):
    height, width = frame.shape[:2]
    char_x = width // 2
    char_y = height - 280
    
    character = np.zeros((height, width, 3), dtype=np.float32)
    
    body_radius = 30
    dress_wave = math.sin(time * 2) * 5
    dress_wave2 = math.sin(time * 1.5 + 1) * 3
    
    dress_bottom = np.array([
        [char_x - 40, char_y + 60],
        [char_x - 20 + dress_wave, char_y + 120 + dress_wave2],
        [char_x + 20 + dress_wave2, char_y + 120 - dress_wave],
        [char_x + 40, char_y + 60]
    ], np.int32)
    cv2.fillPoly(character, [dress_bottom], (0.85, 0.9, 0.95))
    
    dress_top = np.array([
        [char_x - 30, char_y + 10],
        [char_x - 15, char_y + 60],
        [char_x + 15, char_y + 60],
        [char_x + 30, char_y + 10]
    ], np.int32)
    cv2.fillPoly(character, [dress_top], (0.9, 0.92, 0.98))
    
    left_sleeve = np.array([
        [char_x - 30, char_y + 10],
        [char_x - 60 + dress_wave, char_y + 40],
        [char_x - 55 + dress_wave2, char_y + 70],
        [char_x - 25, char_y + 30]
    ], np.int32)
    cv2.fillPoly(character, [left_sleeve], (0.88, 0.91, 0.97))
    
    right_sleeve = np.array([
        [char_x + 30, char_y + 10],
        [char_x + 60 + dress_wave2, char_y + 40],
        [char_x + 55 + dress_wave, char_y + 70],
        [char_x + 25, char_y + 30]
    ], np.int32)
    cv2.fillPoly(character, [right_sleeve], (0.88, 0.91, 0.97))
    
    cv2.circle(character, (char_x, char_y - 20), 15, (0.92, 0.85, 0.8), -1)
    
    hair_wave = math.sin(time * 1.2) * 3
    hair_left = np.array([
        [char_x - 15, char_y - 35],
        [char_x - 35 + hair_wave, char_y - 50],
        [char_x - 40 + hair_wave, char_y - 20],
        [char_x - 15, char_y - 25]
    ], np.int32)
    cv2.fillPoly(character, [hair_left], (0.15, 0.12, 0.1))
    
    hair_right = np.array([
        [char_x + 15, char_y - 35],
        [char_x + 35 + hair_wave, char_y - 50],
        [char_x + 40 + hair_wave, char_y - 20],
        [char_x + 15, char_y - 25]
    ], np.int32)
    cv2.fillPoly(character, [hair_right], (0.15, 0.12, 0.1))
    
    hair_back = np.array([
        [char_x - 10, char_y - 25],
        [char_x, char_y - 60 + hair_wave],
        [char_x + 10, char_y - 25]
    ], np.int32)
    cv2.fillPoly(character, [hair_back], (0.12, 0.1, 0.08))
    
    cv2.circle(character, (char_x - 5, char_y - 22), 2, (0.2, 0.2, 0.2), -1)
    cv2.circle(character, (char_x + 5, char_y - 22), 2, (0.2, 0.2, 0.2), -1)
    
    cv2.ellipse(character, (char_x, char_y - 15), (3, 2), 0, 0, 360, (0.5, 0.4, 0.4), -1)
    
    frame = cv2.addWeighted(frame, 1, character, 1, 0)
    
    return np.clip(frame, 0, 1)

def draw_distant_figures(frame, time):
    height, width = frame.shape[:2]
    
    figures = np.zeros((height, width, 3), dtype=np.float32)
    
    positions = [
        (width // 2 - 180, height - 280),
        (width // 2 - 130, height - 290),
        (width // 2 + 130, height - 290),
        (width // 2 + 180, height - 280)
    ]
    
    for idx, (x, y) in enumerate(positions):
        sway = math.sin(time * 0.8 + idx) * 2
        
        body = np.array([
            [x - 8, y + sway],
            [x - 5, y - 25 + sway],
            [x + 5, y - 25 + sway],
            [x + 8, y + sway]
        ], np.int32)
        cv2.fillPoly(figures, [body], (0.4, 0.45, 0.55))
        
        cv2.circle(figures, (x, int(y - 30 + sway)), 6, (0.5, 0.5, 0.55), -1)
        
        robe_wave = math.sin(time * 1.5 + idx) * 2
        robe = np.array([
            [x - 8, y + sway],
            [x - 15 + robe_wave, y + 15 + sway],
            [x + 15 + robe_wave, y + 15 + sway],
            [x + 8, y + sway]
        ], np.int32)
        cv2.fillPoly(figures, [robe], (0.35, 0.4, 0.5))
    
    frame = cv2.addWeighted(frame, 1, figures, 0.8, 0)
    
    return np.clip(frame, 0, 1)

def draw_sect_leader(frame, time):
    height, width = frame.shape[:2]
    leader_x = width // 2
    leader_y = height - 350
    
    leader = np.zeros((height, width, 3), dtype=np.float32)
    
    sway = math.sin(time * 0.3) * 1
    
    robe_top = np.array([
        [leader_x - 25, leader_y + sway],
        [leader_x - 15, leader_y - 40 + sway],
        [leader_x + 15, leader_y - 40 + sway],
        [leader_x + 25, leader_y + sway]
    ], np.int32)
    cv2.fillPoly(leader, [robe_top], (0.5, 0.5, 0.6))
    
    robe_wave = math.sin(time * 0.8) * 3
    robe_bottom = np.array([
        [leader_x - 25, leader_y + sway],
        [leader_x - 45 + robe_wave, leader_y + 50 + sway],
        [leader_x + 45 + robe_wave, leader_y + 50 + sway],
        [leader_x + 25, leader_y + sway]
    ], np.int32)
    cv2.fillPoly(leader, [robe_bottom], (0.45, 0.45, 0.55))
    
    cv2.circle(leader, (leader_x, int(leader_y - 45 + sway)), 10, (0.9, 0.85, 0.75), -1)
    
    beard_wave = math.sin(time * 1.2) * 2
    beard = np.array([
        [leader_x - 8, leader_y - 38 + sway],
        [leader_x - 15 + beard_wave, leader_y - 10 + sway],
        [leader_x + 15 + beard_wave, leader_y - 10 + sway],
        [leader_x + 8, leader_y - 38 + sway]
    ], np.int32)
    cv2.fillPoly(leader, [beard], (0.9, 0.9, 0.85))
    
    cv2.circle(leader, (leader_x - 3, int(leader_y - 47 + sway)), 2, (0.2, 0.2, 0.2), -1)
    cv2.circle(leader, (leader_x + 3, int(leader_y - 47 + sway)), 2, (0.2, 0.2, 0.2), -1)
    
    frame = cv2.addWeighted(frame, 1, leader, 0.9, 0)
    
    return np.clip(frame, 0, 1)

def add_ambient_effects(frame, lightning_intensity, time):
    flicker = 0.95 + lightning_intensity * 0.1
    frame = frame * flicker
    
    rain_layer = np.zeros(frame.shape[:2], dtype=np.float32)
    for i in range(100):
        drop_x = int((time * 50 + i * 37) % frame.shape[1])
        drop_y = int((time * 100 + i * 53) % frame.shape[0])
        cv2.line(rain_layer, (drop_x, drop_y), (drop_x, drop_y + 10), 0.08, 1)
    
    frame[:, :, 2] += rain_layer * 0.5
    frame[:, :, 1] += rain_layer * 0.3
    
    fog = np.zeros(frame.shape[:2], dtype=np.float32)
    cv2.ellipse(fog, (frame.shape[1] // 2, frame.shape[0] - 50), (300, 80), 0, 0, 360, 0.15, -1)
    fog = cv2.GaussianBlur(fog, (51, 51), 20)
    frame[:, :, 1] += fog * 0.3
    frame[:, :, 2] += fog * 0.5
    
    return np.clip(frame, 0, 1)

def generate_video(output_path, duration=6, fps=24):
    width = 1920
    height = 1080
    total_frames = duration * fps
    
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    lightning_state = 0
    lightning_cooldown = 0
    lightning_seed = 0
    
    for frame_idx in range(total_frames):
        time = frame_idx / fps
        
        progress = frame_idx / total_frames
        zoom_factor = 1.0 + progress * 0.2
        vertical_shift = progress * 50
        
        frame = create_gradient_sky(height, width, time)
        
        frame = draw_moon(frame, time)
        frame = draw_clouds(frame, time)
        frame = draw_cloud_platform(frame, time)
        frame = draw_sect_leader(frame, time)
        frame = draw_distant_figures(frame, time)
        frame = draw_female_character(frame, time)
        
        lightning_cooldown -= 1
        if lightning_cooldown <= 0 and np.random.random() < 0.02:
            lightning_state = 1.0
            lightning_cooldown = np.random.randint(60, 180)
            lightning_seed = frame_idx
        
        if lightning_state > 0:
            lightning_state *= 0.7
            lightning_state = max(0, lightning_state)
        
        frame = draw_lightning(frame, lightning_state, lightning_seed)
        frame = add_ambient_effects(frame, lightning_state, time)
        
        frame = (frame * 255).astype(np.uint8)
        
        out.write(frame)
        
        if frame_idx % fps == 0:
            print(f"Progress: {frame_idx // fps}/{duration}s")
    
    out.release()
    print(f"Video saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    output_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/public/final_video.mp4"
    generate_video(output_path, duration=6, fps=24)