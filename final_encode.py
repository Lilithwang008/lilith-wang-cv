import subprocess
import os

FFMPEG_PATH = r'C:\Users\lilit\AppData\Roaming\Python\Python311\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe'

input_video = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public/fentianqin_ep1_final.mp4'
output_video = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public/fentianqin_ep1_h264.mp4'

gezhu_audio = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage/voiceover/gezhu.mp3'
suyi_audio = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage/voiceover/suyi.mp3'

print("Step 1: Re-encoding video with H.264 codec...")
cmd1 = f'"{FFMPEG_PATH}" -i "{input_video}" -c:v libx264 -profile:v high -level 4.0 -pix_fmt yuv420p -movflags +faststart -vf scale=1920:1080 -c:a copy "{output_video}" -y'
result = subprocess.run(cmd1, shell=True, capture_output=True, text=True)
print("Exit code:", result.returncode)
if result.stderr:
    print("Stderr:", result.stderr[-500:] if len(result.stderr) > 500 else result.stderr)

print("\nStep 2: Adding voiceover audio...")
if os.path.exists(gezhu_audio) and os.path.exists(suyi_audio):
    final_output = 'c:/Users/lilit/Documents/trae_projects/AI Learning/public/fentianqin_ep1_with_audio.mp4'
    
    cmd2 = f'"{FFMPEG_PATH}" -i "{output_video}" -i "{gezhu_audio}" -i "{suyi_audio}" ' \
           f'-filter_complex "[1:a]adelay=36000|36000[a1]; [2:a]adelay=54000|54000[a2]; [a1][a2]amix=inputs=2:duration=first[aout]" ' \
           f'-map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "{final_output}" -y'
    result = subprocess.run(cmd2, shell=True, capture_output=True, text=True)
    print("Exit code:", result.returncode)
    if result.stderr:
        print("Stderr:", result.stderr[-500:] if len(result.stderr) > 500 else result.stderr)
    
    print(f"\nFinal video saved: {final_output}")
else:
    print("Voiceover files not found, skipping audio addition")
    final_output = output_video

print("\nVerifying final video...")
import cv2
cap = cv2.VideoCapture(final_output)
print("Video opened:", cap.isOpened())
print("FPS:", cap.get(cv2.CAP_PROP_FPS))
print("Frames:", int(cap.get(cv2.CAP_PROP_FRAME_COUNT)))
print("Size:", int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), 'x', int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)))
cap.release()

size = os.path.getsize(final_output)
print("File size:", size / (1024 * 1024), "MB")

print("\nDone!")