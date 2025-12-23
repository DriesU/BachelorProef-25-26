import pretty_midi
import numpy as np
import torch
import cv2
from pathlib import Path
from src.preprocess import preprocess_frame

class MidiLabeler:
    def __init__(self, midi_path, pitch_min=60, pitch_max=71):
        self.midi = pretty_midi.PrettyMIDI(midi_path)
        self.pitch_min = pitch_min
        self.pitch_max = pitch_max
        self.num_keys = pitch_max - pitch_min + 1

        # verzamel alle noten
        self.notes = []
        for inst in self.midi.instruments:
            self.notes.extend(inst.notes)

    def label_at_time(self, t):
        """
        t = tijd in seconden
        return: np.array [num_keys] met 0/1
        """
        label = np.zeros(self.num_keys, dtype=np.float32)

        for note in self.notes:
            if note.start <= t <= note.end:
                if self.pitch_min <= note.pitch <= self.pitch_max:
                    idx = note.pitch - self.pitch_min
                    label[idx] = 1.0

        return label

class PianoVAMDataset(torch.utils.data.Dataset):
    def __init__(
        self,
        video_path,
        midi_path,
        frame_step=3,
        pitch_min=60,
        pitch_max=71,
    ):
        self.video_path = video_path
        self.midi_labeler = MidiLabeler(midi_path, pitch_min, pitch_max)

        self.cap = cv2.VideoCapture(video_path)
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))

        self.frame_indices = list(range(0, self.frame_count, frame_step))

    def __len__(self):
        return len(self.frame_indices)

    def __getitem__(self, idx):
        frame_idx = self.frame_indices[idx]
        self.cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)

        ret, frame = self.cap.read()
        if not ret:
            raise RuntimeError("Frame kon niet gelezen worden")

        t = frame_idx / self.fps
        label = self.midi_labeler.label_at_time(t)

        frame = preprocess_frame(frame)

        frame_tensor = torch.tensor(frame).unsqueeze(0).float()
        label_tensor = torch.tensor(label)

        return frame_tensor, label_tensor
