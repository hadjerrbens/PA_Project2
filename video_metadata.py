"""MEMBER C owns this file.
 Part B: video metadata extraction
Description: Reads a video with OpenCV and saves its metadata (name, format,
             size, fps, number of frames, duration) in video_metadata.json.
Usage: path_to_video
"""
import json
import os
import sys
import cv2
 #cv2 is the OpenCV library, used for video processing

from config import VIDEO_FILE, VIDEO_JSON #this is the default video file and the output JSON file

def extract_metadata(video_path):
    # Check that the file exists
    if not os.path.isfile(video_path):
        raise ValueError(f"File not found: {video_path}")

    # Load in a video capture object
    cap = cv2.VideoCapture(video_path)

    try:
        # Check that OpenCV can open it as a video
        if not cap.isOpened():
            raise ValueError(f"This is not a video file: {video_path}")

        # Read the properties of the video
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        # duration = number of frames / frames per second
        # If fps is 0 we cannot divide, so duration is 0
        if fps > 0:
            duration = total_frames / fps
        else:
            duration = 0

        # os.path.splitext gives the extension (like ".mp4"), [1:] removes the dot
        metadata = {
            "file_name": os.path.basename(video_path),
            "file_format": os.path.splitext(video_path)[1][1:],
            "frame_width": width,
            "frame_height": height,
            "fps": round(fps, 2),
            "total_frames": total_frames,
            "duration_seconds": round(duration, 2),
        }
        return metadata
    finally:
        # Once we are done with the video, we have to release it
        # (finally = it runs even if there was an error)
        cap.release()

#save the metadata dictionary in a JSON file 
def save_metadata(metadata, path=VIDEO_JSON):
    # Write the dictionary in a JSON file
    with open(path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4)

def main():
    # Video path from the command line, or the default video from config.py
    if len(sys.argv) > 1:
        video_path = sys.argv[1]
    else:
        video_path = VIDEO_FILE

    try:
        metadata = extract_metadata(video_path)
    except ValueError as e:
        # Clean message, the program does not crash
        print(f"Error: {e}")
        return

    print(json.dumps(metadata, indent=4))
    save_metadata(metadata)
    print(f"Saved to {VIDEO_JSON}")


if __name__ == "__main__":
    main()