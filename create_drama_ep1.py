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

def overlay_image(background, overlay, x, y, w=None, h=None, alpha=None):
    if overlay is None:
        return background
    if w is not None or h is not None:
        if w is None:
            w = int(overlay.shape[1] * h / overlay.shape[0])
        if h is None:
            h = int(overlay.shape[0] * w / overlay.shape[1])
        overlay = cv2.resize(overlay, (w, h))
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

def create_scene_frame(scene_img, offset_y=0, offset_x=0):
    h, w = scene_img.shape[:2]
    scale = max(WIDTH / w, HEIGHT / h)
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
    suyi_img = load_image(SUYI_PATH)
    gezhu_img = load_image(GEZHU_PATH)
    zhifa_a_img = load_image(ZHIFA_A_PATH)
    zhifa_b_img = load_image(ZHIFA_B_PATH)
    
    print("=== 开始制作《焚天琴》第一集 ===")
    all_frames = []
    
    print("镜头001：素衣坠落祭坛 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, int(p * 30))
        frame = overlay_image(frame, suyi_img, WIDTH//2-150, HEIGHT//2+100, 320)
        lightning = 1.0 - (i % 48) / 3 if i % 48 < 3 else 0
        frame = create_lightning_effect(frame, lightning)
        frame = create_dark_mask(frame)
        if p > 0.7:
            frame = add_text(frame, "（雷声轰鸣）", WIDTH//2-200, HEIGHT-80, 0.8)
        all_frames.append(frame)
    
    print("镜头002：素衣最后的气音 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = np.full((HEIGHT, WIDTH, 3), (20, 25, 40), np.uint8)
        frame = overlay_image(frame, suyi_img, WIDTH//2-300, HEIGHT//2-100, 600)
        lightning = 1.0 - (i % 30) / 2 if i % 30 < 2 else 0
        frame = create_lightning_effect(frame, lightning)
        blood = np.zeros((HEIGHT, WIDTH, 3), np.float32)
        cv2.ellipse(blood, (WIDTH//2+50, HEIGHT//2+80), (60, 30), 30, 0, 360, (50, 10, 10), -1)
        frame = cv2.addWeighted(frame.astype(np.float32), 1, blood, 0.4, 0).astype(np.uint8)
        if p > 0.6:
            frame = add_text(frame, "师……尊……", WIDTH//2-150, HEIGHT-60, 0.7)
        all_frames.append(frame)
    
    print("镜头003：阁主宣判 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img)
        frame = overlay_image(frame, gezhu_img, WIDTH//2-200, HEIGHT//2-200, 450)
        frame = overlay_image(frame, suyi_img, WIDTH//2-100, HEIGHT//2+150, 200, alpha=0.6)
        frame = create_dark_mask(frame)
        if p > 0.5:
            frame = add_text(frame, "琴骨尽碎，替劫无用。执法堂，拖下去，喂万魔窟。", WIDTH//2-500, HEIGHT//2-300, 0.7)
        all_frames.append(frame)
    
    print("镜头004：执法弟子拖行 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img, int(p * 50))
        suyi_x = WIDTH//2-80 + int(p * 100)
        frame = overlay_image(frame, suyi_img, suyi_x, HEIGHT//2+100, 180, alpha=0.8)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2-250+int(p*100), HEIGHT//2+80, 150)
        frame = overlay_image(frame, zhifa_b_img, WIDTH//2+100+int(p*100), HEIGHT//2+80, 150)
        if p > 0.3:
            frame = add_text(frame, "可惜了，上个月还听她弹《清心咒》", WIDTH//2-350, HEIGHT-100, 0.5)
            frame = add_text(frame, "闭嘴，阁主听得见。", WIDTH//2+50, HEIGHT-60, 0.5)
        all_frames.append(frame)
    
    print("镜头005：手指划过地面 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = np.full((HEIGHT, WIDTH, 3), (15, 20, 35), np.uint8)
        hand_x = WIDTH//2 + int(p * 200)
        frame = overlay_image(frame, suyi_img, hand_x-100, HEIGHT//2-50, 300)
        if p > 0.7:
            frame = add_text(frame, "（手指痉挛）", WIDTH//2-100, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头006：拖向深渊 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img)
        frame = overlay_image(frame, suyi_img, WIDTH//2-60+int(p*150), HEIGHT//2+120, 150, alpha=0.7)
        edge = np.ones((HEIGHT, WIDTH), np.float32)
        for j in range(WIDTH):
            t = j / WIDTH
            if t > 0.8:
                edge[:, j] = 1 - ((t-0.8)/0.2) * 0.8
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
        b = int(p * 20)
        frame = np.full((HEIGHT, WIDTH, 3), (b, b+5, b+15), np.uint8)
        if p > 0.5:
            frame = add_text(frame, "咚……咚……咚……", WIDTH//2-150, HEIGHT//2, 0.8)
        all_frames.append(frame)
    
    print("镜头008：主观视角苏醒 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = create_scene_frame(scene_img, int(np.sin(i*0.1)*30))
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
        frame = np.full((HEIGHT, WIDTH, 3), (25, 30, 50), np.uint8)
        frame = overlay_image(frame, suyi_img, WIDTH//2-150, HEIGHT//2-200, 400)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2+100, HEIGHT//2-100, 250, alpha=0.7)
        if p > 0.5:
            frame = add_text(frame, "这手……不是我的。", WIDTH//2-180, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头010：猛然抬头 (3秒)")
    total_frames = 3 * FPS
    for i in range(total_frames):
        p = i / total_frames
        frame = np.full((HEIGHT, WIDTH, 3), (20, 25, 40), np.uint8)
        frame = overlay_image(frame, suyi_img, WIDTH//2-200, HEIGHT//2, 450)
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
        frame = overlay_image(frame, suyi_img, WIDTH//2-120, HEIGHT//2+int(p*80), 280)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2-350+int(p*60), HEIGHT//2+60, 180)
        frame = overlay_image(frame, zhifa_b_img, WIDTH//2+180+int(p*60), HEIGHT//2+60, 180)
        if p > 0.5:
            frame = add_text(frame, "嘶……肋骨断了三根？疼疼疼……这身体什么情况？", WIDTH//2-400, HEIGHT-60, 0.6)
        all_frames.append(frame)
    
    print("镜头012：弟子震惊 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = np.full((HEIGHT, WIDTH, 3), (15, 20, 35), np.uint8)
        frame = overlay_image(frame, zhifa_a_img, WIDTH//2-300-int(p*80), HEIGHT//2, 250)
        frame = overlay_image(frame, zhifa_b_img, WIDTH//2+100-int(p*60), HEIGHT//2+30, 250)
        if p > 0.4:
            frame = add_text(frame, "尸……尸体动了！", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "她……她不是断气了吗？！", WIDTH//2+50, HEIGHT-40, 0.6)
        all_frames.append(frame)
    
    print("镜头013：确认死亡 (3秒)")
    for i in range(3 * FPS):
        p = i / (3 * FPS)
        frame = np.full((HEIGHT, WIDTH, 3), (20, 25, 40), np.uint8)
        frame = overlay_image(frame, suyi_img, WIDTH//2-250, HEIGHT//2-50, 550)
        if p > 0.6:
            frame = add_text(frame, "死了。真死了。摸不着脉，探不着气。", WIDTH//2-350, HEIGHT-80, 0.6)
            frame = add_text(frame, "行吧，附赠一具……那我算哪门子东西？", WIDTH//2-400, HEIGHT-40, 0.5)
        all_frames.append(frame)
    
    print("镜头014：阁主下令抽骨 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img)
        frame = overlay_image(frame, gezhu_img, WIDTH//2-180, HEIGHT//2-250, 420)
        frame = overlay_image(frame, suyi_img, WIDTH//2-60, HEIGHT//2+150, 150)
        frame = create_dark_mask(frame)
        if p > 0.5:
            frame = add_text(frame, "残魂附体？你连我徒儿一根手指都比不上。执法堂，抽骨。", WIDTH//2-550, HEIGHT//2-300, 0.6)
        all_frames.append(frame)
    
    print("镜头015：素衣站起 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = create_scene_frame(scene_img)
        frame = overlay_image(frame, suyi_img, WIDTH//2-100, HEIGHT//2+50-int(p*80), 250)
        if p > 0.5:
            frame = add_text(frame, "抽骨……就是把琴骨挖出来是吧？", WIDTH//2-300, HEIGHT-80, 0.6)
            frame = add_text(frame, "这具身体原主就是这么死的？", WIDTH//2-280, HEIGHT-40, 0.5)
        all_frames.append(frame)
    
    print("镜头016：素衣反驳 (4秒)")
    for i in range(4 * FPS):
        p = i / (4 * FPS)
        frame = np.full((HEIGHT, WIDTH, 3), (20, 30, 50), np.uint8)
        frame = overlay_image(frame, suyi_img, WIDTH//2-200, HEIGHT//2-50, 450)
        spotlight = np.zeros((HEIGHT, WIDTH), np.float32)
        cv2.ellipse(spotlight, (WIDTH//2, HEIGHT//2), (400, 300), 0, 0, 360, 0.3, -1)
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