# Narration

The current film uses six recordings of the founder reading the revised demo script. The recordings were made locally on 2026-12-17. Raw recordings remain outside the repository in `/Users/elena/andres/Andres/Nami-voiceover/`; the processed scene takes are `assets/audio/narration/human-scene-*.wav`.

`assets/audio/narration/voice.wav` is the assembled 66.933-second, mono, 48 kHz PCM narration stem. The take positions and selected words are in [timing.json](timing.json). Each take has a 70 Hz high-pass filter, loudness normalization and short edge fades. The speaker’s delivery is preserved without changing its speed or pitch.

[script.txt](script.txt) reflects the spoken delivery, including the additional “actually” in the reflection and closing. [captions.srt](captions.srt) uses locally generated Whisper small.en word timings. Capitalization of Nami and the transcription of “adapted” were corrected against the intended script. Captions are selectable and off by default in the MP4.

The recorder, selected-take manifest, raw files and transcription remain in the local recording directory. `source/export/recorded-voice.py` documents the one-time assembly and scene retiming from those recordings. To repeat that preparation, start from unretimed scene templates; the checked-in project is already prepared and can render directly.

The synthetic reference takes from the previous edit were removed during cleanup. They remain available in Git history.
