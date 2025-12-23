from pathlib import Path

ROOT = Path("D:/Bachelor_project/data/PianoVAM")

video_files = list((ROOT / "Video").rglob("*.mp4"))
midi_files = list((ROOT / "MIDI").rglob("*.mid"))

print(f"Videos: {len(video_files)}")
print(f"MIDI files: {len(midi_files)}")

print("\n2024-02-14_19-10-09.mp4:")
print(video_files[0])

print("\n2024-02-14_19-10-09.mid:")
print(midi_files[0])
