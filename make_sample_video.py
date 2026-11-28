"""
make_sample_video.py - helper (not graded). Creates data/sample_video.mp4 so Part B runs out of the box.
Replace it with your own video (any .mp4/.avi) and run: python video_metadata.py path/to/video.mp4
"""
import os

import cv2
import numpy as np

from config import VIDEO_FILE

os.makedirs(os.path.dirname(VIDEO_FILE), exist_ok=True)
w, h, fps, seconds = 640, 360, 24, 5
writer = cv2.VideoWriter(VIDEO_FILE, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
for i in range(fps * seconds):
    frame = np.full((h, w, 3), (40, 40, 40), np.uint8)
    cv2.circle(frame, (50 + i * 4 % (w - 100), h // 2), 30, (0, 180, 255), -1)
    cv2.putText(frame, f"frame {i}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    writer.write(frame)
writer.release()
print("Created", VIDEO_FILE)
