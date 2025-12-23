import cv2
from src.dataset import MidiLabeler

video_path = "D:/Bachelor_project/data/PianoVAM/Video/2024-02-14_19-10-09.mp4"
midi_path = "D:/Bachelor_project/data/PianoVAM/MIDI/2024-02-14_19-10-09.mid"

cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)

frame_idx = 402  # rond 6.7 sec
cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)

ret, frame = cap.read()
cap.release()

t = frame_idx / fps
labeler = MidiLabeler(midi_path)
label = labeler.label_at_time(t)

print(f"Time: {t:.3f}s")
print("Label:", label)
