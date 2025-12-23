from src.dataset import MidiLabeler

midi_path = "D:/Bachelor_project/data/PianoVAM/MIDI/2024-02-14_19-10-09.mid"
labeler = MidiLabeler(midi_path)

# test op 6.70 seconden (waar je noten zag)
t = 6.70
label = labeler.label_at_time(t)

print("Active keys:")
for i, v in enumerate(label):
    if v == 1:
        print("Pitch", 60 + i)
