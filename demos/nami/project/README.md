# Nami · Chase your curiosity

A 66.933-second, 1920 × 1080 HyperFrames film at 30 fps, narrated by the founder. The AI-project setup is adapted from the earlier demo; the reflection and teaching example are an illustrative exchange written for this edit.

## Edit the film

Six mounted compositions run at 0, 6.333, 14.767, 26.900, 43.767 and 54.300 seconds. They retain the source names `scene-1` through `scene-5` and `scene-7`; the unused scene six has been removed. Each mounted file contains visible copy, camera positions and seekable animation. `assets/style.css` sets typography, colours and UI geometry. `index.html` holds the master timeline and three audio faders.

- [Spoken script](source/voice/script.txt), [word timings and take positions](source/voice/timing.json), and [recording notes](source/voice/README.md).
- [Music and interface sounds](source/score/README.md): an original 114 BPM sampled score with speech ducking and 52 synchronized Foley events.
- [Selectable English captions](source/voice/captions.srt), retimed to the actual voice recordings.
- [Adapted dialogue](source/clean-dialogue.json), including the illustrative teaching path and lesson project.

## Render locally

Install Node.js 24, Python 3 and FFmpeg (including ffprobe). Run `npm install` in this directory to install HyperFrames 0.10.2. The fonts, recorded narration and music are included. The current voice recordings and score are included; rendering requires no speech model. Regenerating the sampled score additionally requires macOS and Swift.

Run from this directory. The launcher binds the project HTTP listener to the approved origin `http://127.0.0.1:5174`. Run each command after the previous one finishes with port 5174 available.

```sh
mkdir -p ../renders/qa
node source/export/hyperframes.mjs preflight
node source/export/hyperframes.mjs check --json
node source/export/hyperframes.mjs render --fps 30 --quality delivery --workers 2 --max-bitrate 12M -o ../renders/qa/picture-mix.mp4
python3 source/export/finish.py ../renders/qa/picture-mix.mp4 ../renders/nami-demo-polished.mp4
```

The finishing step measures the actual rendered mix, performs two-pass loudness normalization, preserves the video stream and adds the timed captions. To preview changes in Studio, run `node node_modules/hyperframes/bin/hyperframes.mjs preview --port 5174 --no-open` from this directory, then open <http://127.0.0.1:5174>.

## Visual credits

The compass, ink borders and chat treatment are from Nami. DM Sans and Manrope are the locally supplied fonts, each with its copyright and SIL Open Font License 1.1 notice embedded. The supplied GSAP runtime retains its original license header. The Claude and earlier Nami films were visual and rhythmic references. All footage in this edit was rendered from these compositions.
