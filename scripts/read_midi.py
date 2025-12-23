import pretty_midi

midi_path = "D:/Bachelor_project/data/PianoVAM/MIDI/2024-02-14_19-10-09.mid"  # vul exact pad in

midi = pretty_midi.PrettyMIDI(midi_path)

for instrument in midi.instruments:
    for note in instrument.notes[:10]:
        print(
            f"Pitch: {note.pitch}, "
            f"Start: {note.start:.3f}, "
            f"End: {note.end:.3f}"
        )
