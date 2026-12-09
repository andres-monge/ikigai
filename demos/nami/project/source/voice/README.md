# Narration

The seven scene takes use **Emma** (`bf_emma`), a synthetic British English voice from Kokoro v1.0. The score and effects can be mixed against `assets/audio/narration/voice.wav`, a 60-second, mono, 24 kHz, 24-bit PCM stem. Each individual take is in the same folder. Its absolute timeline placement is recorded as `takeStart` in [timing.json](timing.json).

The [approved narration](script.txt) includes “chasing” in the opening and the selected “With Nami you get a personalized companion…” line in scene six. The name was voiced as /ˈnɑːmiː/. Sentence punctuation and the pause at the final contrast were adjusted for delivery. Speech was synthesized in complete scene-length takes using the listed model speeds.

The [selectable captions](captions.srt) use the approved spelling and actual synthesis timings. Each cue begins at the corresponding phrase’s first phoneme. Their line breaks can be edited independently from the picture. The project keeps the session adaptation credit off screen.

## Source and verification

- Kokoro-ONNX 0.6.1 and ONNX Runtime 1.32.0 ran locally in an isolated Python 3.12 environment. The model weights are Apache 2.0 and the inference wrapper is MIT. The packaged film uses the generated narration. [Model card](https://huggingface.co/hexgrad/Kokoro-82M) · [Inference project and licenses](https://github.com/thewh1teagle/kokoro-onnx#license).
- The ONNX v1.0 weights and voices were retrieved via the configured company dependency mirror. Both matched the checksums pinned in HyperFrames 0.10.2. The local timing pass exposed the model’s own rounded token durations as a second graph output. [Upstream model files](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0).
- The unprompted offline Whisper small transcription recovered every spoken word in all seven takes after punctuation, case and British/American orthography were normalized. Each take is present sample-for-sample in its window. The final word ends inside the last window.
- FFmpeg measured the voice stem at −20.0 LUFS integrated and −2.1 dBTP. Master SHA-256 `37a9ff78925b9bdf4eb91ddfe3347e59944c6924f5598cdeb38d3a097e20c63c`.
