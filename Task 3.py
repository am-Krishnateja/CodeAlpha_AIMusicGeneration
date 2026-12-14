
import glob
import random
import numpy as np
from collections import defaultdict
from music21 import converter, note, stream


def load_music():
    midi_files = glob.glob("midi_files/*.mid")
    all_notes = []

    if not midi_files:
        print("No MIDI files found in the dataset folder.")
        return []

    for file in midi_files:
        try:
            song = converter.parse(file)

            for item in song.flatten().notes:
                if item.isNote:
                    all_notes.append(item.pitch.midi)

                elif item.isChord:
                    all_notes.append(item.root().midi)

        except Exception:
            print("Unable to read:", file)

    return all_notes


def learn_note_patterns(notes):
    patterns = defaultdict(list)

    for i in range(len(notes) - 1):
        current_note = int(notes[i])
        next_note = int(notes[i + 1])

        patterns[current_note].append(next_note)

    return patterns


def generate_music(patterns, total_notes=100):
    if not patterns:
        print("Not enough musical data to generate music.")
        return []

    current_note = random.choice(list(patterns.keys()))
    generated_notes = [current_note]

    for i in range(total_notes):
        possible_notes = patterns.get(current_note)

        if not possible_notes:
            current_note = random.choice(list(patterns.keys()))
        else:
            current_note = random.choice(possible_notes)

        generated_notes.append(current_note)

    return generated_notes


def save_music(generated_notes):
    music = stream.Stream()

    for pitch in generated_notes:
        musical_note = note.Note(int(pitch))
        musical_note.quarterLength = 1
        music.append(musical_note)

    music.write("midi", fp="generated_music.mid")

    print("\nMusic generated successfully!")
    print("Total notes:", len(generated_notes))
    print("Saved as: generated_music.mid")


def main():
    print("========== AI MUSIC GENERATOR ==========")

    notes = load_music()

    if len(notes) < 2:
        print("Please provide MIDI files containing enough notes.")
        return

    notes = np.array(notes)

    print("Musical notes loaded:", len(notes))

    patterns = learn_note_patterns(notes)

    print("Learning musical patterns completed.")

    generated_notes = generate_music(patterns)

    if generated_notes:
        save_music(generated_notes)


if __name__ == "__main__":
    main()
