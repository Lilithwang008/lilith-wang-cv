import cv2
import numpy as np
import subprocess
import os

FFMPEG_PATH = r'C:\Users\lilit\AppData\Roaming\Python\Python311\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe'

SCENE_PATH = r'C:\短剧\Photo\jimeng-2026-07-09-6576-深夜妙音阁洗骨池巨型浮空悬崖古风祭坛，盘绕雕花龙纹石柱、八角洗骨池水潭、带血迹石....png'
SUYI_PATH = r'C:\短剧\Photo\素衣.png'
GEZHU_PATH = r'C:\短剧\Photo\阁主.png'
ZHIFA_A_PATH = r'C:\短剧\Photo\执法甲.png'
ZHIFA_B_PATH = r'C:\短剧\Photo\执法已.png'

OUTPUT_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public'
FINAL_OUTPUT = f'{OUTPUT_DIR}/fentianqin_ep1_final.mp4'

WIDTH = 1920
HEIGHT = 1080
FPS = 24
DURATION = 60

def load_image(path):
    img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    return img

def grabcut_keyout(img):
    mask = np.zeros(img.shape[:2], np.uint8)
    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    
    h, w = img.shape[:2]
    margin = int(min(h, w) * 0.05)
    rect = (margin, margin, w - margin * 2, h - margin * 2)
    
    cv2.grabCut(img, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT)
    mask2 = np.where((mask == 2) | (mask == 0), 0, 255).astype('uint8')
    
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask2 = cv2.morphologyEx(mask2, cv2.MORPH_CLOSE, kernel)
    mask2 = cv2.morphologyEx(mask2, cv2.MORPH_OPEN, kernel)
    
    return np.dstack((img, mask2))

def color_correct_char(img):
    if img.shape[2] == 4:
        rgb = img[:, :, :3].astype(np.float32)
        alpha = img[:, :, 3]
    else:
        rgb = img.astype(np.float32)
        alpha = None
    
    rgb *= 0.65
    rgb[:, :, 0] = np.clip(rgb[:, :, 0] + 10, 0, 255)
    rgb[:, :, 1] = np.clip(rgb[:, :, 1] + 5, 0, 255)
    rgb[:, :, 2] = np.clip(rgb[:, :, 2] - 8, 0, 255)
    
    result = rgb.astype(np.uint8)
    if alpha is not None:
        result = np.dstack((result, alpha))
    return result

def overlay_char(background, overlay, x, y, w=None, h=None, alpha=1.0):
    if overlay is None:
        return background
    
    orig_h, orig_w = overlay.shape[:2]
    if w is not None or h is not None:
        if w is None:
            w = int(orig_w * h / orig_h)
        if h is None:
            h = int(orig_h * w / orig_w)
        overlay = cv2.resize(overlay, (w, h))
    
    rows, cols = overlay.shape[:2]
    x_start = max(0, x)
    y_start = max(0, y)
    x_end = min(background.shape[1], x + cols)
    y_end = min(background.shape[0], y + rows)
    
    if x_start >= x_end or y_start >= y_end:
        return background
    
    overlay_x_start = x_start - x
    overlay_y_start = y_start - y
    overlay_x_end = overlay_x_start + (x_end - x_start)
    overlay_y_end = overlay_y_start + (y_end - y_start)
    
    overlay_crop = overlay[overlay_y_start:overlay_y_end, overlay_x_start:overlay_x_end]
    
    if overlay_crop.shape[2] == 4:
        overlay_alpha = overlay_crop[:, :, 3].astype(float) * alpha / 255.0
        overlay_rgb = overlay_crop[:, :, :3].astype(float)
    else:
        overlay_alpha = np.ones((overlay_crop.shape[0], overlay_crop.shape[1]), dtype=float) * alpha
        overlay_rgb = overlay_crop.astype(float)
    
    shadow_x = x_start + 5
    shadow_y = y_start + 5
    shadow_rows = min(background.shape[0] - shadow_y, overlay_crop.shape[0])
    shadow_cols = min(background.shape[1] - shadow_x, overlay_crop.shape[1])
    
    if shadow_rows > 0 and shadow_cols > 0:
        shadow_alpha = (overlay_alpha[:shadow_rows, :shadow_cols] * 0.2).astype(float)
        bg_shadow_region = background[shadow_y:shadow_y+shadow_rows, shadow_x:shadow_x+shadow_cols].astype(float)
        shadow_result = bg_shadow_region * (1 - shadow_alpha[..., np.newaxis])
        background[shadow_y:shadow_y+shadow_rows, shadow_x:shadow_x+shadow_cols] = shadow_result.astype(np.uint8)
    
    bg_region = background[y_start:y_end, x_start:x_end].astype(float)
    result = bg_region * (1 - overlay_alpha[..., np.newaxis]) + overlay_rgb * overlay_alpha[..., np.newaxis]
    background[y_start:y_end, x_start:x_end] = np.clip(result, 0, 255).astype(np.uint8)
    
    return background

def add_text(frame, text, x, y, font_size=40):
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame, text, (x, y), font, font_size, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(frame, text, (x, y), font, font_size, (255, 255, 255), 2, cv2.LINE_AA)
    return frame

def create_lightning_effect(frame, intensity):
    if intensity <= 0:
        return frame
    flash = np.full_like(frame, (200, 220, 255), dtype=np.float32)
    alpha = intensity * 0.3
    frame = cv2.addWeighted(frame.astype(np.float32), 1 - alpha, flash, alpha, 0)
    return np.clip(frame, 0, 255).astype(np.uint8)

def create_dark_mask(frame):
    mask = np.ones((frame.shape[0], frame.shape[1]), dtype=np.float32)
    for i in range(frame.shape[0]):
        t = i / frame.shape[0]
        if t < 0.3:
            mask[i, :] = 0.35 + (t / 0.3) * 0.35
        elif t > 0.7:
            mask[i, :] = 0.7 - ((t - 0.7) / 0.3) * 0.35
        else:
            mask[i, :] = 0.7
    frame = frame.astype(np.float32)
    frame[:, :, 0] *= mask
    frame[:, :, 1] *= mask
    frame[:, :, 2] *= mask
    return np.clip(frame, 0, 255).astype(np.uint8)

def color_correct_scene(frame):
    frame = frame.astype(np.float32)
    frame[:, :, 0] = np.clip(frame[:, :, 0] + 8, 0, 255)
    frame[:, :, 1] = np.clip(frame[:, :, 1], 0, 255)
    frame[:, :, 2] = np.clip(frame[:, :, 2] - 15, 0, 255)
    frame *= 0.85
    return np.clip(frame, 0, 255).astype(np.uint8)

def create_scene_frame(scene_img, offset_y=0, zoom=1.0):
    h, w = scene_img.shape[:2]
    scale = max(WIDTH / w, HEIGHT / h) * zoom
    img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
    
    start_x = (int(w * scale) - WIDTH) // 2
    start_y = (int(h * scale) - HEIGHT) // 2 + offset_y
    
    if start_y < 0: start_y = 0
    if start_y + HEIGHT > img.shape[0]: start_y = img.shape[0] - HEIGHT
    
    frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
    frame = color_correct_scene(frame)
    return frame

def write_video(frames, output_file):
    temp_file = output_file.replace('.mp4', '_temp.avi')
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(temp_file, fourcc, FPS, (WIDTH, HEIGHT))
    
    for frame in frames:
        out.write(frame)
    
    out.release()
    
    cmd = f'"{FFMPEG_PATH}" -i "{temp_file}" -c:v libx264 -profile:v high -level 4.0 -pix_fmt yuv420p -movflags +faststart -y "{output_file}"'
    subprocess.run(cmd, shell=True, capture_output=True)
    os.remove(temp_file)

def main():
    scene_img = load_image(SCENE_PATH)
    suyi_img_raw = load_image(SUYI_PATH)
    gezhu_img_raw = load_image(GEZHU_PATH)
    zhifa_a_img_raw = load_image(ZHIFA_A_PATH)
    zhifa_b_img_raw = load_image(ZHIFA_B_PATH)
    
    print("=== 抠图处理 ===")
    suyi_img = grabcut_keyout(suyi_img_raw)
    gezhu_img = grabcut_keyout(gezhu_img_raw)
    zhifa_a_img = grabcut_keyout(zhifa_a_img_raw)
    zhifa_b_img = grabcut_keyout(zhifa_b_img_raw)
    
    print("=== 人物颜色校正 ===")
    suyi_img = color_correct_char(suyi_img)
    gezhu_img = color_correct_char(gezhu_img)
    zhifa_a_img = color_correct_char(zhifa_a_img)
    zhifa_b_img = color_correct_char(zhifa_b_img)
    
    print("=== 开始制作视频 ===")
    all_frames = []
    
    total_frames = DURATION * FPS
    
    for i in range(total_frames):
        p = i / total_frames
        
        if p < 0.25:
            frame = create_scene_frame(scene_img, int(p * 80), zoom=1.0 + p * 0.15)
            frame = overlay_char(frame, suyi_img, WIDTH//2-120, HEIGHT//2+60, 280)
            
            lightning = 1.0 - (i % 48) / 3 if i % 48 < 3 else 0
            frame = create_lightning_effect(frame, lightning)
            frame = create_dark_mask(frame)
            
            if p > 0.15:
                frame = add_text(frame, "（雷声轰鸣）", WIDTH//2-200, HEIGHT-80, 0.8)
        
        elif p < 0.40:
            frame = create_scene_frame(scene_img, 40 + int((p-0.25) * 60), zoom=1.2)
            frame = overlay_char(frame, suyi_img, WIDTH//2-180, HEIGHT//2-30, 400)
            
            lightning = 1.0 - (i % 30) / 2 if i % 30 < 2 else 0
            frame = create_lightning_effect(frame, lightning)
            
            if p > 0.35:
                frame = add_text(frame, "师……尊……", WIDTH//2-150, HEIGHT-60, 0.7)
        
        elif p < 0.55:
            frame = create_scene_frame(scene_img, -60, zoom=0.85)
            frame = overlay_char(frame, gezhu_img, WIDTH//2-180, HEIGHT//2-260, 400)
            frame = overlay_char(frame, suyi_img, WIDTH//2-80, HEIGHT//2+200, 180, alpha=0.5)
            frame = create_dark_mask(frame)
            
            if p > 0.50:
                frame = add_text(frame, "琴骨尽碎，替劫无用。执法堂，拖下去，喂万魔窟。", WIDTH//2-500, HEIGHT//2-300, 0.7)
        
        elif p < 0.70:
            frame = create_scene_frame(scene_img, int((p-0.55) * 100), zoom=1.0)
            suyi_x = WIDTH//2-50 + int((p-0.55) * 200)
            frame = overlay_char(frame, suyi_img, suyi_x, HEIGHT//2+140, 150, alpha=0.75)
            frame = overlay_char(frame, zhifa_a_img, WIDTH//2-200+int((p-0.55)*200), HEIGHT//2+120, 140)
            frame = overlay_char(frame, zhifa_b_img, WIDTH//2+60+int((p-0.55)*200), HEIGHT//2+120, 140)
            
            if p > 0.65:
                frame = add_text(frame, "可惜了，上个月还听她弹《清心咒》", WIDTH//2-350, HEIGHT-100, 0.5)
        
        elif p < 0.85:
            frame = create_scene_frame(scene_img, 60 + int((p-0.70) * 40), zoom=1.3)
            frame = overlay_char(frame, suyi_img, WIDTH//2-100, HEIGHT//2+int((p-0.70)*60), 260)
            
            if p > 0.80:
                frame = add_text(frame, "嘶……肋骨断了三根？疼疼疼……", WIDTH//2-350, HEIGHT-60, 0.6)
        
        else:
            frame = create_scene_frame(scene_img, zoom=1.1)
            frame = overlay_char(frame, suyi_img, WIDTH//2-150, HEIGHT//2-60, 380)
            
            spotlight = np.zeros((HEIGHT, WIDTH), np.float32)
            cv2.ellipse(spotlight, (WIDTH//2, HEIGHT//2), (350, 260), 0, 0, 360, 0.3, -1)
            spotlight = cv2.GaussianBlur(spotlight, (51, 51), 20)
            frame[:, :, 1] = (frame[:, :, 1].astype(float) + spotlight * 40).astype(np.uint8)
            
            if p > 0.90:
                frame = add_text(frame, "等一下——你们搞献祭抽骨，", WIDTH//2-350, HEIGHT-80, 0.6)
                frame = add_text(frame, "连波形对冲的基本原理都不懂？", WIDTH//2-350, HEIGHT-40, 0.6)
        
        all_frames.append(frame)
        
        if i % (total_frames // 10) == 0:
            print(f'进度: {int(p*100)}%')
    
    print("=== 合成最终视频 ===")
    write_video(all_frames, FINAL_OUTPUT)
    
    size = os.path.getsize(FINAL_OUTPUT)
    print(f"\n最终视频: {FINAL_OUTPUT}")
    print(f"大小: {size / (1024 * 1024):.2f} MB")
    print(f"帧数: {len(all_frames)}")
    print(f"时长: {len(all_frames) / FPS:.1f}秒")

if __name__ == "__main__":
    main()