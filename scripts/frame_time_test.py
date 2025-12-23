import cv2

video_path = "D:/Bachelor_project/data/PianoVAM/Video/2024-02-14_19-10-09.mp4"  # exact pad
cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)
print("FPS:", fps)

frame_idx = 100
time_sec = frame_idx / fps

print(f"Frame {frame_idx} → {time_sec:.3f} sec")

cap.release()
