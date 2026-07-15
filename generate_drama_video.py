import cv2
import numpy as np
import imageio
import os

SCENE_PATH = r'C:\短剧\Photo\jimeng-2026-07-09-6576-深夜妙音阁洗骨池巨型浮空悬崖古风祭坛，盘绕雕花龙纹石柱、八角洗骨池水潭、带血迹石....png'
SUYI_PATH = r'C:\短剧\Photo\素衣.png'
GEZHU_PATH = r'C:\短剧\Photo\阁主.png'
ZHIFA_A_PATH = r'C:\短剧\Photo\执法甲.png'
ZHIFA_B_PATH = r'C:\短剧\Photo\执法已.png'

OUTPUT_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage'
FINAL_OUTPUT = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public/fentianqin_ep1.mp4'

WIDTH = 1920
HEIGHT = 1080
FPS = 24

def load_image(path):
    img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    if img is None:
        print(f"Error: Cannot read image {path}")
        return None
    return img

def overlay_image(background, overlay, x, y, width=None, height=None, alpha=None):
    if overlay is None:
        return background
    
    if width is not None or height is not None:
        if width is None:
            width = int(overlay.shape[1] * height / overlay.shape[0])
        if height is None:
            height = int(overlay.shape[0] * width / overlay.shape[1])
        overlay = cv2.resize(overlay, (width, height))
    
    rows, cols = overlay.shape[:2]
    
    if x < 0:
        overlay = overlay[:, -x:]
        cols = overlay.shape[1]
        x = 0
    if y < 0:
        overlay = overlay[-y:, :]
        rows = overlay.shape[0]
        y = 0
    if x + cols > background.shape[1]:
        overlay = overlay[:, :background.shape[1] - x]
        cols = overlay.shape[1]
    if y + rows > background.shape[0]:
        overlay = overlay[:background.shape[0] - y, :]
        rows = overlay.shape[0]
    
    if overlay.shape[2] == 4:
        if alpha is not None:
            overlay_alpha = overlay[:, :, 3] * alpha
        else:
            overlay_alpha = overlay[:, :, 3]
        overlay_rgb = overlay[:, :, :3]
    else:
        overlay_alpha = np.ones((rows, cols), dtype=np.uint8) * (alpha * 255 if alpha else 255)
        overlay_rgb = overlay
    
    overlay_alpha = overlay_alpha.astype(float) / 255.0
    bg_region = background[y:y+rows, x:x+cols].astype(float)
    ol_region = overlay_rgb.astype(float)
    
    result = bg_region * (1 - overlay_alpha[..., np.newaxis]) + ol_region * overlay_alpha[..., np.newaxis]
    background[y:y+rows, x:x+cols] = result.astype(np.uint8)
    
    return background

def create_lightning(frame, intensity):
    if intensity <= 0:
        return frame
    
    flash = np.full_like(frame, (200, 220, 255), dtype=np.float32)
    alpha = intensity * 0.4
    frame = cv2.addWeighted(frame.astype(np.float32), 1 - alpha, flash, alpha, 0)
    
    return np.clip(frame, 0, 255).astype(np.uint8)

def create_cloud_layer(height, width, time):
    cloud = np.zeros((height, width), dtype=np.float32)
    
    for i in range(6):
        base_x = (time * (3 + i) + i * 150) % (width + 300) - 150
        for j in range(3):
            cx = base_x + j * 80
            cy = 20 + i * 40 + (j - 1) * 20
            cv2.ellipse(cloud, (int(cx), int(cy)), (50, 30), 0, 0, 360, 0.08, -1)
    
    cloud = cv2.GaussianBlur(cloud, (41, 41), 15)
    return np.clip(cloud, 0, 0.25)

def add_rain(frame, time):
    height, width = frame.shape[:2]
    rain = np.zeros((height, width), dtype=np.float32)
    
    for i in range(100):
        rx = int((time * 40 + i * 31) % width)
        ry = int((time * 80 + i * 47) % height)
        cv2.line(rain, (rx, ry), (rx, ry + 8), 0.04, 1)
    
    frame = frame.astype(np.float32)
    frame[:, :, 2] += rain * 0.25
    frame[:, :, 1] += rain * 0.15
    return np.clip(frame, 0, 255).astype(np.uint8)

def generate_shot_01(scene_img):
    duration = 3
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_01.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        zoom = 1.0 + progress * 0.15
        shift_y = progress * 50
        
        h, w = scene_img.shape[:2]
        scale = max(WIDTH / w, HEIGHT / h)
        img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
        
        start_x = (int(w * scale) - WIDTH) // 2
        start_y = (int(h * scale) - HEIGHT) // 2 + int(shift_y)
        
        frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
        
        if frame.shape[0] != HEIGHT or frame.shape[1] != WIDTH:
            frame = cv2.resize(frame, (WIDTH, HEIGHT))
        
        lightning_intensity = 0
        if i > 30 and (i - 30) % 40 == 0:
            lightning_intensity = 1.0
        frame = create_lightning(frame, lightning_intensity)
        
        cloud_layer = create_cloud_layer(frame.shape[0], frame.shape[1], i / FPS)
        frame = frame.astype(np.float32)
        frame[:, :, 0] -= cloud_layer * 255 * 0.25
        frame[:, :, 1] -= cloud_layer * 255 * 0.2
        frame[:, :, 2] -= cloud_layer * 255 * 0.15
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        frame = add_rain(frame, i / FPS)
        
        blue_tint = np.full_like(frame, (10, 25, 45), dtype=np.float32)
        frame = cv2.addWeighted(frame.astype(np.float32), 0.9, blue_tint, 0.1, 0)
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜01完成")

def generate_shot_02(scene_img, suyi_img):
    duration = 4
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_02.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        h, w = scene_img.shape[:2]
        scale = max(WIDTH / w, HEIGHT / h)
        img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
        
        start_x = (int(w * scale) - WIDTH) // 2 + int(progress * 20)
        start_y = (int(h * scale) - HEIGHT) // 2 + 50
        
        frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
        
        if frame.shape[0] != HEIGHT or frame.shape[1] != WIDTH:
            frame = cv2.resize(frame, (WIDTH, HEIGHT))
        
        suyi_x = WIDTH // 2 - 120
        suyi_y = HEIGHT // 2 + 50
        
        sway = np.sin(i * 0.05) * 2
        frame = overlay_image(frame, suyi_img, suyi_x + int(sway), suyi_y, width=280)
        
        blood_effect = np.zeros(frame.shape, dtype=np.float32)
        cv2.ellipse(blood_effect, (suyi_x + 140, suyi_y + 200), (80, 40), 30, 0, 360, (30, 10, 10), -1)
        frame = cv2.addWeighted(frame.astype(np.float32), 1, blood_effect, 0.3, 0)
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        lightning_flash = np.sin(i * 0.1) * 0.05
        frame = (frame.astype(np.float32) * (0.95 + lightning_flash)).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜02完成")

def generate_shot_03(suyi_img):
    duration = 2
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_03.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        frame[:, :] = (20, 30, 50)
        
        if progress < 0.5:
            alpha = progress * 2
        else:
            alpha = 1.0
        
        suyi_x = WIDTH // 2 - 200
        suyi_y = HEIGHT // 2 - 100
        
        zoom = 1.0 + progress * 0.3
        frame = overlay_image(frame, suyi_img, suyi_x, suyi_y, width=int(500 * zoom), alpha=alpha)
        
        eye_glow = np.zeros((HEIGHT, WIDTH), dtype=np.float32)
        cv2.circle(eye_glow, (WIDTH // 2, HEIGHT // 2 + 20), 30, 0.3, -1)
        eye_glow = cv2.GaussianBlur(eye_glow, (31, 31), 10)
        frame[:, :, 2] = (frame[:, :, 2].astype(float) + eye_glow * 255).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜03完成")

def generate_shot_04(scene_img, suyi_img):
    duration = 3
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_04.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        h, w = scene_img.shape[:2]
        scale = max(WIDTH / w, HEIGHT / h)
        img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
        
        start_x = (int(w * scale) - WIDTH) // 2
        start_y = (int(h * scale) - HEIGHT) // 2
        
        frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
        
        suyi_x = WIDTH // 2 - 150
        suyi_y = HEIGHT // 2
        
        frame = overlay_image(frame, suyi_img, suyi_x, suyi_y, width=300)
        
        hand_pos = suyi_x + 100 + np.sin(i * 0.1) * 5
        cv2.circle(frame, (int(hand_pos), suyi_y + 80), 15, (200, 180, 160), -1)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜04完成")

def generate_shot_05(scene_img, gezhu_img):
    duration = 4
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_05.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        frame[:, :] = (15, 25, 45)
        
        gezhu_x = WIDTH // 2 - 180
        gezhu_y = HEIGHT // 2 - 50
        
        sway = np.sin(i * 0.03) * 3
        frame = overlay_image(frame, gezhu_img, gezhu_x + int(sway), gezhu_y, width=400)
        
        glow = np.zeros((HEIGHT, WIDTH), dtype=np.float32)
        cv2.ellipse(glow, (WIDTH // 2, HEIGHT // 2 + 100), (300, 200), 0, 0, 360, 0.1, -1)
        glow = cv2.GaussianBlur(glow, (51, 51), 20)
        frame[:, :, 0] = (frame[:, :, 0].astype(float) + glow * 100).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜05完成")

def generate_shot_06(suyi_img):
    duration = 3
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_06.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        frame[:, :] = (20, 35, 55)
        
        suyi_x = WIDTH // 2 - 250
        suyi_y = HEIGHT // 2 - 50
        
        zoom = 1.0 - progress * 0.1
        frame = overlay_image(frame, suyi_img, suyi_x, suyi_y, width=int(550 * zoom))
        
        smile_intensity = progress
        mouth_glow = np.zeros((HEIGHT, WIDTH), dtype=np.float32)
        cv2.circle(mouth_glow, (WIDTH // 2 + 30, HEIGHT // 2 + 80), 20, smile_intensity * 0.2, -1)
        frame[:, :, 1] = (frame[:, :, 1].astype(float) + mouth_glow * 255).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜06完成")

def generate_shot_07(scene_img):
    duration = 3
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_07.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        h, w = scene_img.shape[:2]
        scale = max(WIDTH / w, HEIGHT / h)
        img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
        
        start_x = (int(w * scale) - WIDTH) // 2
        start_y = (int(h * scale) - HEIGHT) // 2
        
        frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
        
        frame = (frame.astype(np.float32) * (0.85 + progress * 0.15)).astype(np.uint8)
        
        freeze_effect = np.zeros((HEIGHT, WIDTH, 3), dtype=np.float32)
        cv2.rectangle(freeze_effect, (0, 0), (WIDTH, HEIGHT), (30, 40, 60), -1)
        frame = cv2.addWeighted(frame.astype(np.float32), 1 - progress * 0.2, freeze_effect, progress * 0.2, 0)
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜07完成")

def generate_shot_08(suyi_img):
    duration = 4
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_08.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        frame[:, :] = (15, 30, 50)
        
        suyi_x = WIDTH // 2 - 200
        suyi_y = HEIGHT // 2 - 80
        
        frame = overlay_image(frame, suyi_img, suyi_x, suyi_y, width=450)
        
        bone_glow = np.zeros((HEIGHT, WIDTH), dtype=np.float32)
        glow_intensity = progress * 0.6 + np.sin(i * 0.2) * 0.2
        cv2.ellipse(bone_glow, (WIDTH // 2 + 20, HEIGHT // 2 + 60), (60, 100), 0, 0, 360, glow_intensity, -1)
        bone_glow = cv2.GaussianBlur(bone_glow, (21, 21), 10)
        frame[:, :, 2] = (frame[:, :, 2].astype(float) + bone_glow * 200).astype(np.uint8)
        
        subtitle = "等等……你们搞献祭，连'波形对冲'的基本原理都不懂？亏你们还玩音乐。"
        if progress > 0.3:
            cv2.putText(frame, subtitle, (50, HEIGHT - 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜08完成")

def generate_shot_09(scene_img, gezhu_img, zhifa_a_img, zhifa_b_img):
    duration = 5
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_09.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        h, w = scene_img.shape[:2]
        scale = max(WIDTH / w, HEIGHT / h)
        img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
        
        start_x = (int(w * scale) - WIDTH) // 2
        start_y = (int(h * scale) - HEIGHT) // 2
        
        frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
        
        gezhu_x = WIDTH // 2 - 160
        gezhu_y = HEIGHT // 2 - 100
        frame = overlay_image(frame, gezhu_img, gezhu_x, gezhu_y, width=350)
        
        zhifa_a_x = WIDTH // 2 - 500
        zhifa_a_y = HEIGHT // 2 + 20
        frame = overlay_image(frame, zhifa_a_img, zhifa_a_x, zhifa_a_y, width=200)
        
        zhifa_b_x = WIDTH // 2 + 300
        zhifa_b_y = HEIGHT // 2 + 40
        frame = overlay_image(frame, zhifa_b_img, zhifa_b_x, zhifa_b_y, width=200)
        
        shake = np.sin(i * 0.1) * 2
        frame = frame[max(0, int(shake)):min(HEIGHT, HEIGHT + int(shake)), max(0, int(shake)):min(WIDTH, WIDTH + int(shake))]
        if frame.shape[0] < HEIGHT or frame.shape[1] < WIDTH:
            frame = cv2.resize(frame, (WIDTH, HEIGHT))
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜09完成")

def generate_shot_10(suyi_img):
    duration = 3
    frames = duration * FPS
    
    writer = imageio.get_writer(f'{OUTPUT_DIR}/shot_10.mp4', fps=FPS, codec='h264',
                                ffmpeg_params=['-profile:v', 'high', '-level', '4.0', '-preset', 'medium', '-movflags', '+faststart'])
    
    for i in range(frames):
        progress = i / frames
        
        frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
        frame[:, :] = (10, 20, 40)
        
        suyi_x = WIDTH // 2 - 180
        suyi_y = HEIGHT // 2 - 60
        
        frame = overlay_image(frame, suyi_img, suyi_x, suyi_y, width=420)
        
        bone_glow = np.zeros((HEIGHT, WIDTH), dtype=np.float32)
        glow_intensity = 0.3 + progress * 0.5 + np.sin(i * 0.3) * 0.2
        cv2.ellipse(bone_glow, (WIDTH // 2 + 30, HEIGHT // 2 + 80), (50, 90), 0, 0, 360, glow_intensity, -1)
        bone_glow = cv2.GaussianBlur(bone_glow, (15, 15), 5)
        frame[:, :, 2] = (frame[:, :, 2].astype(float) + bone_glow * 220).astype(np.uint8)
        
        if progress > 0.5:
            cv2.putText(frame, "第一集完", (WIDTH // 2 - 100, HEIGHT - 80), cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 200, 150), 3)
        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        writer.append_data(frame)
    
    writer.close()
    print("分镜10完成")

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    scene_img = load_image(SCENE_PATH)
    suyi_img = load_image(SUYI_PATH)
    gezhu_img = load_image(GEZHU_PATH)
    zhifa_a_img = load_image(ZHIFA_A_PATH)
    zhifa_b_img = load_image(ZHIFA_B_PATH)
    
    if scene_img is None or suyi_img is None or gezhu_img is None or zhifa_a_img is None or zhifa_b_img is None:
        print("Error: Missing image assets")
        return
    
    generate_shot_01(scene_img)
    generate_shot_02(scene_img, suyi_img)
    generate_shot_03(suyi_img)
    generate_shot_04(scene_img, suyi_img)
    generate_shot_05(scene_img, gezhu_img)
    generate_shot_06(suyi_img)
    generate_shot_07(scene_img)
    generate_shot_08(suyi_img)
    generate_shot_09(scene_img, gezhu_img, zhifa_a_img, zhifa_b_img)
    generate_shot_10(suyi_img)
    
    print("\n所有分镜视频生成完成！")
    print(f"输出目录: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()