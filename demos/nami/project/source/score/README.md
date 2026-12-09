# Nami demo music and interface sounds

The 60-second cue is an original composition in D major at 90 BPM. The electric piano opens on A and D. The initial suggestion brings in a soft kick and brushed skin. The harmony moves through G major when the request becomes an experiment. A bass note marks the project brief at 24 seconds. The percussion drops away before the return at 29 seconds. Widely spaced keyboard notes carry the reflection, the opening figure returns with the app proposal at 46 seconds, and a D6/9 chord begins the close at 54 seconds.

## Files and mix

Place `../../assets/audio/score/music.wav` and `../../assets/audio/score/foley.wav` at 0.000 seconds. Each is a stereo 48 kHz, 24-bit PCM file of exactly 2,880,000 frames. Music measures −32.5 LUFS integrated and peaks at −18.2 dBTP. Start at unity under a voice near −16 LUFS integrated. The effects peak at −27.9 dBTP. The effects track contains two uneven groups of close, dry key taps starting at 12.21 and 13.61 seconds, then the send control at 16.00 seconds.

The three music stems in `../../assets/audio/score/stems/` sum to `music.wav` at unity within two integer counts at 24 bits. Use either the music mix or the three music stems. The separate effects track accompanies either version. All five tracks decode to the same duration. The brushes are silent throughout the 35–46 second reflection and the score tail decays before the final frame.

## Editing the composition

`compose.py` contains the chord voicings, motif variations, bass pickups, percussion, key taps, send sound, panning and room reflections. Chord and melody positions are in quarter notes from the start. Effects positions are absolute seconds. `events.csv` lists individual events after the seeded timing and velocity variations. `levels.json` contains FFmpeg EBU R128 measurements of the delivered files.

To regenerate the source audio, run `python3 compose.py` with NumPy installed and FFmpeg on the path. Outputs resolve relative to the project. Changing the note tables or timbres regenerates the music mix, stems, effects and event list.

## Provenance

The notes, arrangement, virtual instruments, percussion and interface sounds were composed and synthesized for the Nami demo using mathematical oscillators and seeded noise. All sound in these files originates in this script. The project can distribute, edit and reuse the score, effects and stems with the demo without stock-media attribution or a third-party sample license.
