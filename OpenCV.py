import cv2
import numpy as np
import random

class VideoWriter:
    def __init__(self, video_name, fps, img_size):
        self.fourcc = cv2.VideoWriter_fourcc('m', 'p', '4', 'v')
        self.video = cv2.VideoWriter(video_name, self.fourcc, fps, img_size)
        self.width, self.height = img_size
        self.frame = np.zeros((int(self.height), int(self.width), 3), np.uint8)

    def create_line(self, xy0, xy1, color=(255, 255, 255)):
        cv2.line(self.frame, tuple(map(int, xy0)), tuple(map(int, xy1)), color)

    def clear(self):
        self.frame = np.zeros((int(self.height), int(self.width), 3), np.uint8)

    def update(self):
        frame = cv2.resize(self.frame, (self.width, self.height), interpolation=cv2.INTER_CUBIC)
        self.video.write(frame)

    def release(self):
        self.video.release()