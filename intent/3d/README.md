# 3D illustration of the shared-tool tightening example

`web/intent-3d.html` is a Three.js scene of the forklift plant (three lines, tool crib, AGV, NR7, MES, QMS and the
Arrowhead Local Cloud). It plays the I-tool intent: Translator, Validator and Compiler, then the accepted Recipe
(3 Actions, 9 Steps) as it runs, while L1 and L3 queue for NR7. The page runs on a fixed 58 s timeline,
`renderAt(t)`, with play/pause, scrubbing and a free camera. `web/intent.html` embeds it together with the
video `web/media/intent-3d.mp4`.

The video is rendered from the same page, frame by frame, with headless Chrome:

```
npm i three@0.160.0                                   # local copy, so frames render offline
pip install playwright
python3 capture.py stills /tmp 9 25.5 31 49           # JPEG stills at chosen times (s)
python3 capture.py scene 0 29 a.mp4                   # 30 fps, 1920x1080
python3 capture.py scene 29 58 b.mp4
printf "file a.mp4\nfile b.mp4\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart ../../web/media/intent-3d.mp4
```

Set `CHROME` if Chrome is not at `/usr/bin/google-chrome`. `?capture=1` hides the controls and stops the clock.
