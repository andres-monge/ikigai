# Nami demo

[Watch or download the finished film](renders/nami-demo-polished.mp4) · [Edit and render the film](project/README.md)

The one-minute demo follows a question from a Nami test session: “Would I enjoy AI research?” The seven editable scenes, narration takes, score, sound effects and captions are in [the HyperFrames project](project/).

To start editing on another laptop, install Node.js 24 and run these commands from the repository root:

```sh
cd demos/nami/project
npm install
node node_modules/hyperframes/bin/hyperframes.mjs preview --port 5174 --no-open
```

Open <http://127.0.0.1:5174> to preview the film. Stop the preview before rendering. The [render instructions](project/README.md#render-locally) cover the picture, audio mix and selectable English captions.
