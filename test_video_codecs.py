import cv2
import numpy as np

output_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/public/final_video.mp4"

width = 1920
height = 1080
fps = 24
duration = 6
total_frames = fps * duration

codecs_to_try = [
    ('avc1', 'H.264'),
    ('mp4v', 'MPEG-4'),
    ('vp09', 'VP9'),
]

for fourcc_code, codec_name in codecs_to_try:
    try:
        fourcc = cv2.VideoWriter_fourcc(*fourcc_code)
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        if not out.isOpened():
            print(f"FAILED: {codec_name} ({fourcc_code}) - VideoWriter not opened")
            continue
        
        for i in range(total_frames):
            frame = np.zeros((height, width, 3), dtype=np.uint8)
            frame[:, :, 2] = int(100 + np.sin(i * 0.1) * 50)
            frame[:, :, 1] = int(50 + np.cos(i * 0.08) * 30)
            out.write(frame)
        
        out.release()
        
        cap = cv2.VideoCapture(output_path)
        if cap.isOpened():
            print(f"SUCCESS: {codec_name} ({fourcc_code}) - File size: {cv2.VideoCapture(output_path).get(cv2.CAP_PROP_FRAME_COUNT)} frames")
            cap.release()
        else:
            print(f"FAILED: {codec_name} ({fourcc_code}) - Cannot reopen file")
            
    except Exception as e:
        print(f"ERROR: {codec_name} ({fourcc_code}) - {str(e)}")

print("Done testing codecs")