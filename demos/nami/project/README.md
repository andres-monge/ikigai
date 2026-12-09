# Nami · Chase your curiosity

A 60-second, 1920 × 1080 HyperFrames film at 30 fps. The dialogue is a condensed reconstruction of real Nami sessions. The experiment was tried. Talking to potential users is the proposed next project.

## Edit the film

The seven files in `compositions/` run in order at 0, 8, 18, 29, 35, 46 and 54 seconds. Each contains the visible copy, camera positions and seekable animation for that scene. `assets/style.css` sets the typography, colours and UI geometry. The master timeline and the three audio faders are in `index.html`. A volume envelope dips the score under “beginner walkthrough.”

- [Approved spoken script](source/voice/script.txt) and [wording, cues and take positions](source/voice/timing.json). Scene six uses the final personalized-companion line.
- [Narration and voice credits](source/voice/README.md). Seven editable takes and the combined voice stem are in `assets/audio/narration/`.
- [Music and effects](source/score/README.md). The score, separate stems, event list and synthesis source are included.
- [English captions](source/voice/captions.srt) are selectable in the exported MP4. [Adapted source dialogue](source/clean-dialogue.json) records the example used on screen.

## Render locally

Install Node.js 24, Python 3 and FFmpeg (including ffprobe). Run `npm install` in this directory to install HyperFrames 0.10.2. The fonts, recorded narration and music are included. Generating new narration takes requires the voice model linked above.

Run from this directory. The launcher binds the project HTTP listener to the approved origin `http://127.0.0.1:5174`. Run each command after the previous one finishes with port 5174 available.

```sh
mkdir -p ../renders/qa
node source/export/hyperframes.mjs preflight
node source/export/hyperframes.mjs check --json
node source/export/hyperframes.mjs render --fps 30 --quality delivery --workers 2 --max-bitrate 12M -o ../renders/qa/picture-mix.mp4
python3 source/export/finish.py ../renders/qa/picture-mix.mp4 ../renders/nami-demo-polished.mp4
```

The finishing step measures the actual rendered mix, applies one master gain, preserves the video stream and adds the timed captions. To preview changes in Studio, run `node node_modules/hyperframes/bin/hyperframes.mjs preview --port 5174 --no-open` from this directory, then open <http://127.0.0.1:5174>.

## Visual credits

The compass, ink borders and chat treatment are from Nami. DM Sans and Manrope are the locally supplied fonts, each with its copyright and SIL Open Font License 1.1 notice embedded. The supplied GSAP runtime retains its original license header. The Claude and earlier Nami films were visual and rhythmic references. All footage in this edit was rendered from these compositions.
