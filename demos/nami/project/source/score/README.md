# Nami demo music and interface sounds

The current film uses `assets/audio/score/upbeat-music.wav` and `upbeat-foley.wav`, both stereo 48 kHz, 24-bit PCM. Place them at time zero with the faders at unity, as configured in `index.html`.

The original composition is in D major at 114 BPM. Electric piano, fingered bass, drum kit and occasional vibraphone phrases play a syncopated groove. The music drops beneath each narration phrase and releases into the pauses reserved for reading the dialogue. It resolves to D and fades at the close. A broad midrange cut leaves room for the voice.

`upbeat.py` writes the note arrangement and the Foley. `render-midi.swift` renders the music through the sampled General MIDI instruments supplied with macOS. The system sound bank is not copied into the project. Regeneration requires macOS, Swift, Python with NumPy, and FFmpeg:

```sh
python3 source/score/upbeat.py
```

`upbeat-notes.json` contains the exact note events. `upbeat-events.json` contains 52 interface sound events. The weighted typing bursts match the character timing in scene two; separate events mark the link paste and send-button press. Quieter sounds accompany message arrivals and card or camera movement. All interface sounds are synthesized from oscillators and seeded noise.

The Claude reference at <https://www.youtube.com/watch?v=Gy1jSeSzAhk> informed the direction for motion and sound. No music, audio or picture from that video is included in the exported film.

The earlier 90 BPM score and its unused stems and generation files were removed during cleanup. They remain available in Git history.
