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
    
    result = np.dstack((img, mask2))
    return result

def overlay_with_shadow(background, overlay, x, y, w=None, h=None, alpha=1.0):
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
        shadow_alpha = (overlay_alpha[:shadow_rows, :shadow_cols] * 0.25).astype(float)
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
    flash = np.full_like(frame, (220, 230, 255), dtype=np.float32)
    alpha = intensity * 0.35
    frame = cv2.addWeighted(frame.astype(np.float32), 1 - alpha, flash, alpha, 0)
    return np.clip(frame, 0, 255).astype(np.uint8)

def create_dark_mask(frame):
    mask = np.ones((frame.shape[0], frame.shape[1]), dtype=np.float32)
    for i in range(frame.shape[0]):
        t = i / frame.shape[0]
        if t < 0.25:
            mask[i, :] = 0.25 + (t / 0.25) * 0.45
        elif t > 0.65:
            mask[i, :] = 0.7 - ((t - 0.65) / 0.35) * 0.35
        else:
            mask[i, :] = 0.7
    frame = frame.astype(np.float32)
    frame[:, :, 0] *= mask
    frame[:, :, 1] *= mask
    frame[:, :, 2] *= mask
    return np.clip(frame, 0, 255).astype(np.uint8)

def color_correct(frame, target_temperature=4000):
    frame = frame.astype(np.float32)
    
    temperature_diff = (target_temperature - 5500) / 100
    blue_shift = temperature_diff * 3
    red_shift = -temperature_diff * 2
    
    frame[:, :, 0] = np.clip(frame[:, :, 0] + blue_shift, 0, 255)
    frame[:, :, 2] = np.clip(frame[:, :, 2] + red_shift, 0, 255)
    
    return frame.astype(np.uint8)

def darken_character(img):
    if img.shape[2] == 4:
        rgb = img[:, :, :3].astype(np.float32)
        alpha = img[:, :, 3]
    else:
        rgb = img.astype(np.float32)
        alpha = None
    
    rgb *= 0.55
    
    rgb[:, :, 0] = np.clip(rgb[:, :, 0] + 8, 0, 255)
    rgb[:, :, 1] = np.clip(rgb[:, :, 1] + 5, 0, 255)
    rgb[:, :, 2] = np.clip(rgb[:, :, 2] - 10, 0, 255)
    
    result = rgb.astype(np.uint8)
    if alpha is not None:
        result = np.dstack((result, alpha))
    
    return result

def create_scene_frame(scene_img, offset_y=0, offset_x=0, zoom=1.0):
    h, w = scene_img.shape[:2]
    scale = max(WIDTH / w, HEIGHT / h) * zoom
    img = cv2.resize(scene_img, (int(w * scale), int(h * scale)))
    
    start_x = (int(w * scale) - WIDTH) // 2 + offset_x
    start_y = (int(h * scale) - HEIGHT) // 2 + offset_y
    
    if start_y < 0: start_y = 0
    if start_y + HEIGHT > img.shape[0]: start_y = img.shape[0] - HEIGHT
    if start_x < 0: start_x = 0
    if start_x + WIDTH > img.shape[1]: start_x = img.shape[1] - WIDTH
    
    frame = img[start_y:start_y+HEIGHT, start_x:start_x+WIDTH]
    frame = color_correct(frame)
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
    suyi_img = darken_character(suyi_img)
    gezhu_img = darken_character(gezhu_img)
    zhifa_a_img = darken_character(zhifa_a_img)
    zhifa_b_img = darken_character(zhifa_b_img)
    
    print("=== 开始制作《焚天琴》第一集 ===")
    all_frames = []
    
    print("镜头001：素衣坠落祭坛 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, int(p * 40), zoom=1.0 + p * 0.15)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-100, HEIGHT//2+60, 250)
        lightning = 1.0 - (i % 48) / 3 if i % 48 < 3 else 0
        frame = create_lightning_effect(frame, lightning)
        frame = create_dark_mask(frame)
        if p > 0.7:
            frame = add_text(frame, "（雷声轰鸣）", WIDTH//2-200, HEIGHT-80, 0.8)
        all_frames.append(frame)
    
    print("镜头002：素衣最后的气音 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, 50, zoom=1.8)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-200, HEIGHT//2-30, 450)
        lightning = 1.0 - (i % 30) / 2 if i % 30 < 2 else 0
        frame = create_lightning_effect(frame, lightning)
        if p > 0.6:
            frame = add_text(frame, "师……尊……", WIDTH//2-150, HEIGHT-60, 0.7)
        all_frames.append(frame)
    
    print("镜头003：阁主宣判 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, -80, zoom=0.85)
        frame = overlay_with_shadow(frame, gezhu_img, WIDTH//2-160, HEIGHT//2-260, 380)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-60, HEIGHT//2+200, 160, alpha=0.45)
        frame = create_dark_mask(frame)
        if p > 0.5:
            frame = add_text(frame, "琴骨尽碎，替劫无用。执法堂，拖下去，喂万魔窟。", WIDTH//2-500, HEIGHT//2-300, 0.7)
        all_frames.append(frame)
    
    print("镜头004：执法弟子拖行 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, offset_x=int(p * 80), zoom=1.0)
        suyi_x = WIDTH//2-50 + int(p * 150)
        frame = overlay_with_shadow(frame, suyi_img, suyi_x, HEIGHT//2+140, 140, alpha=0.7)
        frame = overlay_with_shadow(frame, zhifa_a_img, WIDTH//2-200+int(p*150), HEIGHT//2+120, 130)
        frame = overlay_with_shadow(frame, zhifa_b_img, WIDTH//2+60+int(p*150), HEIGHT//2+120, 130)
        if p > 0.3:
            frame = add_text(frame, "可惜了，上个月还听她弹《清心咒》", WIDTH//2-350, HEIGHT-100, 0.5)
            frame = add_text(frame, "闭嘴，阁主听得见。", WIDTH//2+50, HEIGHT-60, 0.5)
        all_frames.append(frame)
    
    print("镜头005：手指划过地面 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, 120, zoom=2.0)
        hand_x = WIDTH//2 + int(p * 300)
        frame = overlay_with_shadow(frame, suyi_img, hand_x-60, HEIGHT//2-10, 200)
        if p > 0.7:
            frame = add_text(frame, "（手指痉挛）", WIDTH//2-100, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头006：拖向深渊 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, offset_x=int(p * 100), zoom=1.0)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-40+int(p*200), HEIGHT//2+160, 120, alpha=0.6)
        edge = np.ones((HEIGHT, WIDTH), np.float32)
        for j in range(WIDTH):
            t = j / WIDTH
            if t > 0.7:
                edge[:, j] = 1 - ((t-0.7)/0.3) * 0.95
        frame = frame.astype(np.float32)
        frame[:, :, 0] *= edge
        frame[:, :, 1] *= edge
        frame[:, :, 2] *= edge
        frame = np.clip(frame, 0, 255).astype(np.uint8)
        if p > 0.5:
            frame = add_text(frame, "（风声呜咽）", WIDTH//2-120, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头007：黑屏渐亮 (2秒)")
    for i in range(2 * FPS):
        p = i / (2 * FPS)
        b = int(p * 30)
        frame = np.full((HEIGHT, WIDTH, 3), (b, b+5, b+20), np.uint8)
        if p > 0.5:
            frame = add_text(frame, "咚……咚……咚……", WIDTH//2-150, HEIGHT//2, 0.8)
        all_frames.append(frame)
    
    print("镜头008：主观视角苏醒 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, int(np.sin(i*0.12)*30), zoom=1.2)
        frame = create_dark_mask(frame)
        blur = int((1-p) * 23) * 2 + 1
        if blur > 1:
            frame = cv2.GaussianBlur(frame, (blur, blur), 0)
        if p > 0.6:
            frame = add_text(frame, "什么声音……好吵……", WIDTH//2-200, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头009：发现身体不对 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, 60, zoom=1.7)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-100, HEIGHT//2-150, 300)
        frame = overlay_with_shadow(frame, zhifa_a_img, WIDTH//2+100, HEIGHT//2-60, 200, alpha=0.6)
        if p > 0.5:
            frame = add_text(frame, "这手……不是我的。", WIDTH//2-180, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头010：猛然抬头 (3秒)")
    total_frames = 3 * FPS
    for i in range(total_frames):
        p = i / total_frames
        frame = create_scene_frame(scene_img, zoom=1.4)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-150, HEIGHT//2-30, 380)
        lightning = 0
        if i == int(total_frames * 0.3):
            lightning = 1.0
        elif i == int(total_frames * 0.3) + 1:
            lightning = 0.5
        frame = create_lightning_effect(frame, lightning)
        if p > 0.4:
            frame = add_text(frame, "等等等等！！碰我哪儿呢？！", WIDTH//2-300, HEIGHT-60, 0.7)
        all_frames.append(frame)
    
    print("镜头011：甩开弟子 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.0)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-80, HEIGHT//2+int(p*50), 240)
        frame = overlay_with_shadow(frame, zhifa_a_img, WIDTH//2-300+int(p*100), HEIGHT//2+40, 160)
        frame = overlay_with_shadow(frame, zhifa_b_img, WIDTH//2+140+int(p*100), HEIGHT//2+40, 160)
        if p > 0.5:
            frame = add_text(frame, "嘶……肋骨断了三根？疼疼疼……这身体什么情况？", WIDTH//2-400, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头012：弟子震惊 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.3)
        frame = overlay_with_shadow(frame, zhifa_a_img, WIDTH//2-260-int(p*120), HEIGHT//2-20, 220)
        frame = overlay_with_shadow(frame, zhifa_b_img, WIDTH//2+60-int(p*100), HEIGHT//2+20, 220)
        if p > 0.4:
            frame = add_text(frame, "尸……尸体动了！", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "她……她不是断气了吗？！", WIDTH//2+50, HEIGHT-40, 0.6)
        all_frames.append(frame)
    
    print("镜头013：确认死亡 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.5)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-180, HEIGHT//2-60, 450)
        if p > 0.6:
            frame = add_text(frame, "死了。真死了。摸不着脉，探不着气。", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "行吧，附赠一具……那我算哪门子东西？", WIDTH//2-400, HEIGHT-40, 0.5)
        all_frames.append(frame)
    
    print("镜头014：阁主下令抽骨 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, -100, zoom=0.8)
        frame = overlay_with_shadow(frame, gezhu_img, WIDTH//2-140, HEIGHT//2-240, 350)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-40, HEIGHT//2+180, 130)
        frame = create_dark_mask(frame)
        if p > 0.5:
            frame = add_text(frame, "残魂附体？你连我徒儿一根手指都比不上。执法堂，抽骨。", WIDTH//2-550, HEIGHT//2-300, 0.6)
        all_frames.append(frame)
    
    print("镜头015：素衣站起 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.0)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-60, HEIGHT//2+30-int(p*60), 210)
        if p > 0.5:
            frame = add_text(frame, "抽骨……就是把琴骨挖出来是吧？", WIDTH//2-300, HEIGHT-80, 0.6)
            frame = add_text(frame, "这具身体原主就是这么死的？", WIDTH//2-280, HEIGHT-40, 0.5)
        all_frames.append(frame)
    
    print("镜头016：素衣反驳 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.2)
        frame = overlay_with_shadow(frame, suyi_img, WIDTH//2-150, HEIGHT//2-60, 380)
        spotlight = np.zeros((HEIGHT, WIDTH), np.float32)
        cv2.ellipse(spotlight, (WIDTH//2, HEIGHT//2), (350, 260), 0, 0, 360, 0.3, -1)
        spotlight = cv2.GaussianBlur(spotlight, (51, 51), 20)
        frame[:, :, 1] = (frame[:, :, 1].astype(float) + spotlight * 40).astype(np.uint8)
        if p > 0.4:
            frame = add_text(frame, "等一下——你们搞献祭抽骨，", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "连波形对冲的基本原理都不懂？亏你们还玩音乐。", WIDTH//2-450, HEIGHT-40, 0.6)
        all_frames.append(frame)
    
    print("\n=== 合成最终视频 ===")
    
    write_video(all_frames, FINAL_OUTPUT)
    
    size = os.path.getsize(FINAL_OUTPUT)
    print(f"\n最终视频保存到: {FINAL_OUTPUT}")
    print(f"文件大小: {size / (1024 * 1024):.2f} MB")
    print(f"总帧数: {len(all_frames)}")
    print(f"时长: {len(all_frames) / FPS:.1f}秒")

if __name__ == "__main__":
    main()