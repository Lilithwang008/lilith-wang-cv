import numpy as np
import random
import imageio
from PIL import Image

image_path = "C:/Users/lilit/Documents/trae_projects/AI Learning/generated_image.png"
output_path = "C:/Users/lilit/Documents/trae_projects/AI Learning/generated_video.mp4"

img = np.array(Image.open(image_path))
if img is None:
    print("Error: Could not read image")
    exit(1)

height, width = img.shape[:2]
target_width = 1920
target_height = 1088

fps = 24
duration = 6
total_frames = fps * duration

def crop_to_16_9(frame):
    h, w = frame.shape[:2]
    target_aspect = 16 / 9
    current_aspect = w / h
    
    if current_aspect > target_aspect:
        new_w = int(h * target_aspect)
        x_offset = (w - new_w) // 2
        return frame[:, x_offset:x_offset+new_w]
    else:
        new_h = int(w / target_aspect)
        y_offset = (h - new_h) // 2
        return frame[y_offset:y_offset+new_h, :]

def resize_frame(frame):
    img_pil = Image.fromarray(frame)
    img_pil = img_pil.resize((target_width, target_height), Image.LANCZOS)
    return np.array(img_pil)

def apply_cold_tone(frame):
    result = frame.copy().astype(np.float32)
    result[:, :, 0] = result[:, :, 0] * 0.85 - 15
    result[:, :, 1] = result[:, :, 1] * 0.9 - 8
    result[:, :, 2] = result[:, :, 2] * 1.2 + 20
    return np.clip(result, 0, 255).astype(np.uint8)

def apply_darkening(frame, factor):
    return (frame * factor).astype(np.uint8)

def apply_lightning_effect(frame, intensity):
    if intensity <= 0:
        return frame
    overlay = np.full_like(frame, (240, 250, 255), dtype=np.float32)
    frame_float = frame.astype(np.float32)
    return np.clip(frame_float * (1 - intensity) + overlay * intensity, 0, 255).astype(np.uint8)

def apply_upward_tilt(frame, progress):
    zoom_factor = 1.0 + progress * 0.5
    h, w = frame.shape[:2]
    new_w = int(w / zoom_factor)
    new_h = int(h / zoom_factor)
    x_offset = (w - new_w) // 2
    y_offset_start = int((h - new_h) * 0.55)
    y_offset_end = int((h - new_h) * 0.2)
    y_offset = int(y_offset_start - (y_offset_start - y_offset_end) * progress)
    x_offset = max(0, min(x_offset, w - new_w))
    y_offset = max(0, min(y_offset, h - new_h))
    cropped = frame[y_offset:y_offset+new_h, x_offset:x_offset+new_w]
    img_pil = Image.fromarray(cropped)
    img_pil = img_pil.resize((w, h), Image.LANCZOS)
    return np.array(img_pil)

def apply_dress_wave(frame, progress):
    h, w = frame.shape[:2]
    result = frame.copy()
    wave_start_y = int(h * 0.55)
    wave_end_y = int(h * 0.98)
    
    for y in range(wave_start_y, wave_end_y):
        rel_pos = (y - wave_start_y) / (wave_end_y - wave_start_y)
        wave_amplitude = int(3 * (1 + rel_pos * 0.5))
        wave_frequency = 0.015 + rel_pos * 0.01
        offset = int(np.sin(y * wave_frequency + progress * 3 * np.pi) * wave_amplitude)
        if y < h - 1:
            result[y, :] = np.roll(frame[y, :], offset, axis=1)
    return result

def draw_lightning_bolts(frame, intensity):
    if intensity <= 0:
        return frame
    overlay = frame.copy()
    bolt_count = random.randint(2, 4)
    for _ in range(bolt_count):
        start_x = random.randint(int(target_width * 0.15), int(target_width * 0.85))
        start_y = random.randint(0, int(target_height * 0.25))
        points = [(start_x, start_y)]
        current_x, current_y = start_x, start_y
        while current_y < target_height * 0.9:
            current_x += random.randint(-40, 40)
            current_y += random.randint(50, 100)
            points.append((max(0, min(current_x, target_width - 1)), min(current_y, target_height - 1)))
        for i in range(len(points) - 1):
            thickness = random.randint(2, 5)
            draw_line(overlay, points[i], points[i+1], (255, 255, 255), thickness)
    frame_float = frame.astype(np.float32)
    overlay_float = overlay.astype(np.float32)
    return np.clip(frame_float * (1 - intensity * 0.5) + overlay_float * intensity * 0.5, 0, 255).astype(np.uint8)

def draw_line(img, pt1, pt2, color, thickness):
    x1, y1 = pt1
    x2, y2 = pt2
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy
    
    while True:
        if 0 <= y1 < img.shape[0] and 0 <= x1 < img.shape[1]:
            for t in range(max(1, thickness // 2)):
                for u in range(max(1, thickness // 2)):
                    ny, nx = y1 + t - thickness // 2, x1 + u - thickness // 2
                    if 0 <= ny < img.shape[0] and 0 <= nx < img.shape[1]:
                        img[ny, nx] = color
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy

def apply_global_shake(frame, intensity):
    if intensity <= 0:
        return frame
    dx = random.randint(-int(intensity), int(intensity))
    dy = random.randint(-int(intensity), int(intensity))
    result = np.zeros_like(frame)
    h, w = frame.shape[:2]
    src_x1 = max(0, -dx)
    src_x2 = min(w, w - dx)
    src_y1 = max(0, -dy)
    src_y2 = min(h, h - dy)
    dst_x1 = max(0, dx)
    dst_x2 = min(w, w + dx)
    dst_y1 = max(0, dy)
    dst_y2 = min(h, h + dy)
    result[dst_y1:dst_y2, dst_x1:dst_x2] = frame[src_y1:src_y2, src_x1:src_x2]
    return result

def create_cloud_layer():
    cloud_layer = np.zeros((target_height, target_width, 3), dtype=np.float32)
    for _ in range(8):
        cloud_x = random.randint(0, target_width)
        cloud_y = random.randint(0, int(target_height * 0.4))
        cloud_radius = random.randint(80, 150)
        y, x = np.ogrid[:target_height, :target_width]
        dist_from_center = np.sqrt((x - cloud_x)**2 + (y - cloud_y)**2)
        cloud_layer[dist_from_center <= cloud_radius] = (50, 50, 60)
        cloud_x2 = cloud_x + random.randint(-40, 40)
        cloud_y2 = cloud_y + random.randint(-30, 30)
        dist_from_center2 = np.sqrt((x - cloud_x2)**2 + (y - cloud_y2)**2)
        cloud_layer[dist_from_center2 <= int(cloud_radius * 0.7)] = (40, 40, 50)
    return cloud_layer

cloud_layer = create_cloud_layer()

base_frame = crop_to_16_9(img)
base_frame = resize_frame(base_frame)
base_frame = apply_cold_tone(base_frame)

ffmpeg_params = [
    '-profile:v', 'high',
    '-level', '4.0',
    '-crf', '23',
    '-preset', 'medium',
    '-movflags', '+faststart'
]

writer = imageio.get_writer(output_path, fps=fps, codec='libx264', ffmpeg_params=ffmpeg_params)

for frame_idx in range(total_frames):
    t = frame_idx / fps
    progress = t / duration
    current_frame = base_frame.copy()
    
    current_frame = apply_upward_tilt(current_frame, progress)
    
    base_intensity = 0
    for flash_time in [0.6, 1.4, 2.2, 3.0, 3.8, 4.6, 5.4]:
        diff = abs(t - flash_time)
        if diff < 0.12:
            flash_pulse = max(0, 1 - diff * 10)
            base_intensity = max(base_intensity, flash_pulse * 0.8)
            break
    
    secondary_flash = np.sin(t * np.pi * 16) * 0.1 + 0.12
    lightning_intensity = max(base_intensity, secondary_flash)
    
    if lightning_intensity > 0.08:
        current_frame = draw_lightning_bolts(current_frame, lightning_intensity)
        current_frame = apply_lightning_effect(current_frame, lightning_intensity)
    
    shake_intensity = lightning_intensity * 4
    current_frame = apply_global_shake(current_frame, shake_intensity)
    
    cloud_offset_x = int(t * 5)
    shifted_clouds = np.roll(cloud_layer, cloud_offset_x, axis=1)
    current_frame_float = current_frame.astype(np.float32)
    current_frame = np.clip(current_frame_float + shifted_clouds * 0.3, 0, 255).astype(np.uint8)
    
    ambient_darkening = 0.6 + 0.18 * np.sin(t * np.pi * 8) + lightning_intensity * 0.25
    current_frame = apply_darkening(current_frame, ambient_darkening)
    
    current_frame = apply_dress_wave(current_frame, progress)
    
    frame_noise = np.random.normal(0, 1.5, current_frame.shape).astype(np.int16)
    current_frame = np.clip(current_frame.astype(np.int16) + frame_noise, 0, 255).astype(np.uint8)
    
    writer.append_data(current_frame)
    
    if frame_idx % fps == 0:
        print(f"Progress: {frame_idx}/{total_frames} ({int(progress*100)}%)")

writer.close()
print(f"Video saved to: {output_path}")