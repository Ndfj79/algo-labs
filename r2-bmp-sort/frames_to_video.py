from typing import Any

import cv2
import os

frames_folder = './frames/'
video_name = 'output_video.mp4'


frames = [img for img in os.listdir(frames_folder)]
sorted(frames)
print(frames)
if not frames:
    raise ValueError("Нет изображений для создания видео")


first_image = cv2.imread(os.path.join(frames_folder, frames[0]))
height, width, _ = first_image.shape 


fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter(video_name, fourcc, 40, (width, height))


for frame in frames:
    frame_path = os.path.join(frames_folder, frame)
    v_frame: Any = cv2.imread(frame_path)
    video.write(v_frame)


video.release()
cv2.destroyAllWindows()