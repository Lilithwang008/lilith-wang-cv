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

def remove_background(img, threshold=35):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    bg_color = np.median(hsv[0:30, 0:30], axis=(0, 1))
    
    lower = np.maximum(bg_color - threshold, 0)
    upper = np.minimum(bg_color + threshold, 255)
    
    mask = cv2.inRange(hsv, lower, upper)
    mask = cv2.bitwise_not(mask)
    
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    
    result = np.dstack((img, mask))
    return result

def overlay_image(background, overlay, x, y, w=None, h=None, alpha=1.0):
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
    alpha = intensity * 0.4
    frame = cv2.addWeighted(frame.astype(np.float32), 1 - alpha, flash, alpha, 0)
    return np.clip(frame, 0, 255).astype(np.uint8)

def create_dark_mask(frame):
    mask = np.ones((frame.shape[0], frame.shape[1]), dtype=np.float32)
    for i in range(frame.shape[0]):
        t = i / frame.shape[0]
        if t < 0.3:
            mask[i, :] = 0.3 + (t / 0.3) * 0.4
        elif t > 0.6:
            mask[i, :] = 0.7 - ((t - 0.6) / 0.4) * 0.4
        else:
            mask[i, :] = 0.7
    frame = frame.astype(np.float32)
    frame[:, :, 0] *= mask
    frame[:, :, 1] *= mask
    frame[:, :, 2] *= mask
    return np.clip(frame, 0, 255).astype(np.uint8)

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
    suyi_img = remove_background(suyi_img_raw)
    gezhu_img = remove_background(gezhu_img_raw)
    zhifa_a_img = remove_background(zhifa_a_img_raw)
    zhifa_b_img = remove_background(zhifa_b_img_raw)
    
    print("=== 开始制作《焚天琴》第一集 ===")
    all_frames = []
    
    print("镜头001：素衣坠落祭坛 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, int(p * 30), zoom=1.0 + p * 0.1)
        frame = overlay_image(frame, suyi_img, WIDTH//2-120, HEIGHT//2+80, 280)
        lightning = 1.0 - (i % 48) / 3 if i % 48 < 3 else 0
        frame = create_lightning_effect(frame, lightning)
        frame = create_dark_mask(frame)
        if p > 0.7:
            frame = add_text(frame, "（雷声轰鸣）", WIDTH//2-200, HEIGHT-80, 0.8)
        all_frames.append(frame)
    
    print("镜头002：素衣最后的气音 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.5)
        frame = overlay_image(frame, suyi_img, WIDTH//2-250, HEIGHT//2-50, 550)
        lightning = 1.0 - (i % 30) / 2 if i % 30 < 2 else 0
        frame = create_lightning_effect(frame, lightning)
        blood = np.zeros((HEIGHT, WIDTH, 3), np.float32)
        cv2.ellipse(blood, (WIDTH//2+80, HEIGHT//2+100), (50, 25), 30, 0, 360, (60, 15, 15), -1)
        frame = cv2.addWeighted(frame.astype(np.float32), 1, blood, 0.35, 0).astype(np.uint8)
        if p > 0.6:
            frame = add_text(frame, "师……尊……", WIDTH//2-150, HEIGHT-60, 0.7)
        all_frames.append(frame)
    
    print("镜头003：阁主宣判 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, -50, zoom=0.9)
        frame = overlay_image(frame, gezhu_img, WIDTH//2-180, HEIGHT//2-280, 400)
        frame = overlay_image(frame, suyi_img, WIDTH//2-80, HEIGHT//2+180, 180, alpha=0.5)
        frame = create_dark_mask(frame)
        if p > 0.5:
            frame = add_text(frame, "琴骨尽碎，替劫无用。执法堂，拖下去，喂万魔窟。", WIDTH//2-500, HEIGHT//2-300, 0.7)
        all_frames.append(frame)
    
    print("镜头004：执法弟子拖行 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, offset_x=int(p * 60))
        suyi_x = WIDTH//2-60 + int(p * 120)
        frame = overlay_image(frame, suyi_img, suyi_x, HEIGHT//2+120, 160, alpha=0.75)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2-220+int(p*120), HEIGHT//2+100, 140)
        frame = overlay_image(frame, zhifa_b_img, WIDTH//2+80+int(p*120), HEIGHT//2+100, 140)
        if p > 0.3:
            frame = add_text(frame, "可惜了，上个月还听她弹《清心咒》", WIDTH//2-350, HEIGHT-100, 0.5)
            frame = add_text(frame, "闭嘴，阁主听得见。", WIDTH//2+50, HEIGHT-60, 0.5)
        all_frames.append(frame)
    
    print("镜头005：手指划过地面 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, 100, zoom=1.8)
        hand_x = WIDTH//2 + int(p * 250)
        frame = overlay_image(frame, suyi_img, hand_x-80, HEIGHT//2-30, 250)
        if p > 0.7:
            frame = add_text(frame, "（手指痉挛）", WIDTH//2-100, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头006：拖向深渊 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, offset_x=int(p * 80))
        frame = overlay_image(frame, suyi_img, WIDTH//2-50+int(p*180), HEIGHT//2+140, 140, alpha=0.65)
        edge = np.ones((HEIGHT, WIDTH), np.float32)
        for j in range(WIDTH):
            t = j / WIDTH
            if t > 0.75:
                edge[:, j] = 1 - ((t-0.75)/0.25) * 0.9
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
        b = int(p * 25)
        frame = np.full((HEIGHT, WIDTH, 3), (b, b+5, b+15), np.uint8)
        if p > 0.5:
            frame = add_text(frame, "咚……咚……咚……", WIDTH//2-150, HEIGHT//2, 0.8)
        all_frames.append(frame)
    
    print("镜头008：主观视角苏醒 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, int(np.sin(i*0.1)*25), zoom=1.1)
        frame = create_dark_mask(frame)
        blur = int((1-p) * 19) * 2 + 1
        if blur > 1:
            frame = cv2.GaussianBlur(frame, (blur, blur), 0)
        if p > 0.6:
            frame = add_text(frame, "什么声音……好吵……", WIDTH//2-200, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头009：发现身体不对 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, 80, zoom=1.6)
        frame = overlay_image(frame, suyi_img, WIDTH//2-120, HEIGHT//2-180, 350)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2+120, HEIGHT//2-80, 220, alpha=0.65)
        if p > 0.5:
            frame = add_text(frame, "这手……不是我的。", WIDTH//2-180, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头010：猛然抬头 (3秒)")
    total_frames = 3 * FPS
    for i in range(total_frames):
        p = i / total_frames
        frame = create_scene_frame(scene_img, zoom=1.3)
        frame = overlay_image(frame, suyi_img, WIDTH//2-180, HEIGHT//2-50, 420)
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
        frame = create_scene_frame(scene_img)
        frame = overlay_image(frame, suyi_img, WIDTH//2-100, HEIGHT//2+int(p*60), 260)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2-320+int(p*80), HEIGHT//2+50, 170)
        frame = overlay_image(frame, zhifa_b_img, WIDTH//2+160+int(p*80), HEIGHT//2+50, 170)
        if p > 0.5:
            frame = add_text(frame, "嘶……肋骨断了三根？疼疼疼……这身体什么情况？", WIDTH//2-400, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头012：弟子震惊 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.2)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2-280-int(p*100), HEIGHT//2-30, 230)
        frame = overlay_image(frame, zhifa_b_img, WIDTH//2+80-int(p*80), HEIGHT//2, 230)
        if p > 0.4:
            frame = add_text(frame, "尸……尸体动了！", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "她……她不是断气了吗？！", WIDTH//2+50, HEIGHT-40, 0.6)
        all_frames.append(frame)
    
    print("镜头013：确认死亡 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.4)
        frame = overlay_image(frame, suyi_img, WIDTH//2-220, HEIGHT//2-80, 500)
        if p > 0.6:
            frame = add_text(frame, "死了。真死了。摸不着脉，探不着气。", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "行吧，附赠一具……那我算哪门子东西？", WIDTH//2-400, HEIGHT-40, 0.5)
        all_frames.append(frame)
    
    print("镜头014：阁主下令抽骨 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, -60, zoom=0.85)
        frame = overlay_image(frame, gezhu_img, WIDTH//2-160, HEIGHT//2-260, 380)
        frame = overlay_image(frame, suyi_img, WIDTH//2-50, HEIGHT//2+160, 140)
        frame = create_dark_mask(frame)
        if p > 0.5:
            frame = add_text(frame, "残魂附体？你连我徒儿一根手指都比不上。执法堂，抽骨。", WIDTH//2-550, HEIGHT//2-300, 0.6)
        all_frames.append(frame)
    
    print("镜头015：素衣站起 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img)
        frame = overlay_image(frame, suyi_img, WIDTH//2-80, HEIGHT//2+40-int(p*70), 230)
        if p > 0.5:
            frame = add_text(frame, "抽骨……就是把琴骨挖出来是吧？", WIDTH//2-300, HEIGHT-80, 0.6)
            frame = add_text(frame, "这具身体原主就是这么死的？", WIDTH//2-280, HEIGHT-40, 0.5)
        all_frames.append(frame)
    
    print("镜头016：素衣反驳 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, zoom=1.1)
        frame = overlay_image(frame, suyi_img, WIDTH//2-180, HEIGHT//2-80, 420)
        spotlight = np.zeros((HEIGHT, WIDTH), np.float32)
        cv2.ellipse(spotlight, (WIDTH//2, HEIGHT//2), (380, 280), 0, 0, 360, 0.3, -1)
        spotlight = cv2.GaussianBlur(spotlight, (51, 51), 20)
        frame[:, :, 1] = (frame[:, :, 1].astype(float) + spotlight * 50).astype(np.uint8)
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