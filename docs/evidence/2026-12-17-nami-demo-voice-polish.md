# Nami demo voice and polish · 2026-12-17

Scope: local video export only. This does not establish app or deployed release readiness.

Target: `/Users/elena/.codex/worktrees/nami-demo-polish/ikigai`, branch `codex/nami-demo-polish`, base HEAD `ce60ddc61af934379bfa61225f12aa3e50b75b4a`, with the demo source/assets and this receipt modified. The checkout was clean before this work. Node 24.24.0 and HyperFrames 0.10.2 served the project on `http://127.0.0.1:5174`. No app account, provider journey or database was used.

- **Pass:** six founder takes saved locally and assembled without changing delivery speed or pitch. The revised narration, phrase captions and take/word positions are included with the project.
- **Pass:** local HyperFrames preflight. The final check report `demos/nami/project/.hyperframes/artifacts/checks/67d3ef31-62da-4fbb-915d-614b3192bd29.json` reports no errors or warnings across lint, runtime, layout, contrast, craft and audio.
- **Pass:** eleven inspected picture samples, followed by four focused samples of typing, link paste and send. Raw snapshots are in the project's ignored `.context/recorded-voice-stills/` and `.context/recorded-voice-typing/` directories.
- **Pass:** 2,008-frame HyperFrames export, H.264, 1920 × 1080, 30 fps; 48 kHz stereo AAC; selectable English captions disabled by default; duration 66.933333 seconds. Full FFmpeg decode completed without errors.
- **Pass:** two-pass final audio mastering. Decoded output measured −16.74 LUFS integrated, −1.52 dBTP and 6.0 LU loudness range. Music has a broad speech-range cut and phrase-based ducking. Fifty-two synthesized Foley events follow the picture timings.
- **Partial:** unprompted local Whisper small.en transcription of the final mixed audio matched 99.02% of the scripted word sequence. Differences were singular/plural “interest(s)” and one omitted “and”; no sentence was lost. This is a speech recovery check, not a human listening review.
- **Limitation:** the reference video's visuals were inspected. Its audio tool results were unavailable to the active model; sound direction follows the founder's description. No reference picture or soundtrack was reused.

The picture review caught an empty typed field caused by reading `innerText` from the mounted composition. Reading the question and resource using `textContent` fixed it; focused snapshots confirmed both typed text and pasted link. The initial checker also flagged two reading holds; explicit reading annotations resolved them in the final check. The initial master was quiet because voice peaks limited a single constant gain; two-pass normalization produced the measured final level.

The canonical final MP4 is `demos/nami/renders/nami-demo-polished.mp4`. The identical `nami-demo-andres-voice.mp4` export and temporary vault copy were removed during cleanup. SHA-256: `29881b825121e13ebfce56fa5f848640118be6953f39f7bc65343187a6c65372`.

Raw recordings, selected-take manifest, local transcription, project backup and previous MP4 remain in the private local recording directory outside Git. The recording server was stopped after handoff; check and render listeners exited. No pull request or commit was created.

## Repository cleanup · 2026-12-17

The final film, editable compositions, processed founder takes, current score, generation scripts and captions are retained in the repository. Obsolete scene/audio assets remain in the earlier demo commit. The unlisted upload is <https://youtu.be/vpWLT3I41_g>; signed-out Incognito playback was verified during outreach preparation.

Before removing the worktree, the ignored verification reports and source captures were preserved in the main checkout at `.context/nami-demo-archive-20261217/checks/` and `.context/nami-demo-archive-20261217/project-context/`. These are local evidence, excluded from Git. Raw recordings outside Git were left untouched.

Cleanup verification on Node 24.24.0: HyperFrames preflight and full local `check --json` passed (report `d85f24f0-3ff6-40f5-b2ec-91ef8fe5f981.json`, no errors or warnings); all composition/media and processed-take references resolve; `git diff --check` passed. The canonical MP4 fully decodes with FFmpeg and ffprobe reports H.264 1920 × 1080 at 30 fps, AAC audio, selectable captions, 67.000 seconds container duration and 6,893,935 bytes. Its SHA-256 remains unchanged. This is isolated video-project verification; no app tests or deployment checks were needed or claimed.
