import subprocess
import os

FFMPEG_PATH = r'C:\Users\lilit\AppData\Roaming\Python\Python311\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe'

VOICEOVER_DIR = 'c:/Users/lilit/Documents/trae_projects/AI Learning/footage/voiceover'
os.makedirs(VOICEOVER_DIR, exist_ok=True)

cmd1 = f'"{FFMPEG_PATH}" -f lavfi -i anullsrc=r=44100:cl=stereo -t 4 -q:a 9 -acodec libmp3lame "{VOICEOVER_DIR}/gezhu.mp3" -y'
result = subprocess.run(cmd1, shell=True, capture_output=True)
print("Created gezhu.mp3:", result.returncode == 0)

cmd2 = f'"{FFMPEG_PATH}" -f lavfi -i anullsrc=r=44100:cl=stereo -t 6 -q:a 9 -acodec libmp3lame "{VOICEOVER_DIR}/suyi.mp3" -y'
result = subprocess.run(cmd2, shell=True, capture_output=True)
print("Created suyi.mp3:", result.returncode == 0)

print("\nFiles created:")
for f in os.listdir(VOICEOVER_DIR):
    size = os.path.getsize(os.path.join(VOICEOVER_DIR, f))
    print(f"  {f}: {size / 1024:.2f} KB")