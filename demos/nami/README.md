# Nami demo

[Watch the unlisted YouTube upload](https://youtu.be/vpWLT3I41_g) · [Download the finished film](renders/nami-demo-polished.mp4) · [Edit and render the film](project/README.md)

The 67-second demo follows an AI side project through reflection and a change of direction toward teaching. It uses the founder’s voice, six editable scenes, an original upbeat score, synchronized interface sounds and selectable captions. The teaching exchange is illustrative. All editable assets are in [the HyperFrames project](project/).

To start editing on another laptop, install Node.js 24 and run these commands from the repository root:

```sh
cd demos/nami/project
npm install
node node_modules/hyperframes/bin/hyperframes.mjs preview --port 5174 --no-open
```

Open <http://127.0.0.1:5174> to preview the film. Stop the preview before rendering. The [render instructions](project/README.md#render-locally) cover the picture, audio mix and selectable English captions.
