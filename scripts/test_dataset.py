from src.dataset import PianoVAMDataset

dataset = PianoVAMDataset(
    video_path="D:/Bachelor_project/data/PianoVAM/Video/2024-02-14_19-10-09.mp4",
    midi_path="D:/Bachelor_project/data/PianoVAM/MIDI/2024-02-14_19-10-09.mid",
    frame_step=10,
)

print("Dataset length:", len(dataset))

x, y = dataset[50]

print("Input shape:", x.shape)
print("Label:", y)
