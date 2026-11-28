"""
video_metadata.py - MEMBER C owns this file.

Student(s): <names>
Project: Project 2, Part B: video metadata extraction
Description: <write 1-2 lines about what this module does>
AI-generated code: <X>%. We confirm that we understand all the code.
Usage: python video_metadata.py [path_to_video]
"""
import json
import os
import sys

import cv2

from config import VIDEO_FILE, VIDEO_JSON


def extract_metadata(video_path):
    """
    TODO: open the video with cv2.VideoCapture and return a dict with:
      file_name, file_format (extension without the dot), frame_width, frame_height,
      fps, total_frames, duration_seconds

    Hints:
      - cap.get(cv2.CAP_PROP_FRAME_WIDTH / FRAME_HEIGHT / FPS / FRAME_COUNT)
      - duration = total_frames / fps   (careful: fps can be 0)
      - os.path.splitext(path)[1] gives the extension
      - raise ValueError if the file doesn't exist or cap.isOpened() is False
      - ALWAYS cap.release() (use try/finally)
    """
    raise NotImplementedError("TODO (Member C): implement extract_metadata")


def save_metadata(metadata, path=VIDEO_JSON):
    """TODO: write the dict to `path` as structured JSON (json.dump with indent=4)."""
    raise NotImplementedError("TODO (Member C): implement save_metadata")


def main():
    """
    TODO: take the video path from sys.argv[1] (default VIDEO_FILE), call
    extract_metadata, print it, save it. On error print a clean message (no crash).
    """
    raise NotImplementedError("TODO (Member C): implement main")


if __name__ == "__main__":
    main()
