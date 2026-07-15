import numpy as np
import imageio

output_path = "C:/Users/lilit/Documents/trae_projects/AI Learning/public/test_video.mp4"

width = 1920
height = 1088
fps = 24
duration = 3
total_frames = fps * duration

writer = imageio.get_writer(output_path, fps=fps, codec='libx264')

for i in range(total_frames):
    t = i / fps
    frame = np.zeros((height, width, 3), dtype=np.uint8)
    
    r = np.clip(int(100 + 100 * np.sin(t * np.pi * 2)), 0, 255)
    g = np.clip(int(50 + 100 * np.cos(t * np.pi * 3)), 0, 255)
    b = np.clip(int(150 + 100 * np.sin(t * np.pi * 4)), 0, 255)
    
    frame[:, :, 0] = r
    frame[:, :, 1] = g
    frame[:, :, 2] = b
    
    cx = int(width * (0.5 + 0.3 * np.sin(t * np.pi)))
    cy = int(height * (0.5 + 0.3 * np.cos(t * np.pi)))
    radius = int(100 + 50 * np.sin(t * np.pi * 2))
    
    y, x = np.ogrid[:height, :width]
    dist = np.sqrt((x - cx)**2 + (y - cy)**2)
    frame[dist <= radius] = (255, 255, 255)
    
    writer.append_data(frame)
    if i % fps == 0:
        print(f"Progress: {i}/{total_frames}")

writer.close()
print(f"Test video saved to: {output_path}")