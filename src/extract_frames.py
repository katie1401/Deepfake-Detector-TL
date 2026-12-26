import os
import sys
import cv2
import numpy as np

VIDEO_PATH = "data/samples/video1.mp4"
OUTPUT_DIR = "data/frames"
NUM_FRAMES = 10


def sample_frames(video_path, num_frames):
    # returna list of num_frames BGR frames spread evenly across the video.
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error opening video file:", video_path)
        sys.exit()

    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    print(
        f"Total frames: {total}, FPS: {fps:.1f}, Duration: {total/fps:.1f} seconds")

    indices = np.linspace(0, total - 1, num_frames, dtype=int)
    print(f"Frames to take: {indices}")

    frames = []
    for idx in indices:
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, frame = cap.read()
        if ok:
            frames.append(frame)
    cap.release()
    return frames


frames = sample_frames(VIDEO_PATH, NUM_FRAMES)
print(f"Got {len(frames)} frames, each of shape: {frames[0].shape}")

os.makedirs(OUTPUT_DIR, exist_ok=True)
for i, frame in enumerate(frames):
    cv2.imwrite(f"{OUTPUT_DIR}/frame_{i:02d}.jpg", frame)
print(f"Saved frames to {OUTPUT_DIR}/")
