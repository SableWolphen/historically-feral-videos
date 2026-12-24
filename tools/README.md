# Historically Feral video tools

Code that makes the comic videos from a script in `comic/scripts/` and a scene file in `tools/stories/`. Everything here is free to use.

## What it does

- **Art:** `hf/draw.py` draws the furry characters (big fluffy heads, chunky bodies, period clothes, thin dark outlines, flat color with one hard shadow). `hf/scene.py` draws skies, rooms, maps, the gold sunburst, props, captions, date tags, sound words and speech bubbles.
- **Voice:** `hf/voice.py` reads the narration with Kokoro, a free voice model that runs on your own computer (voice `af_heart`). Years and numbers are turned into words first so they're read naturally.
- **Music:** `hf/music.py` makes light background music from scratch, so there's nothing to license.
- **Video:** `hf/render.py` puts it together: 1080x1920, 30 fps, captions two thirds of the way down, at least 62 seconds.

## Set up once

```
python3 -m pip install pycairo kokoro-onnx soundfile numpy
mkdir -p ~/tts && cd ~/tts
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

Install the fonts Luckiest Guy and Nunito (both free from Google Fonts). Set `HF_KOKORO` and `HF_VOICES` to the two files' paths if they aren't in `/home/claude/tts`. You also need `ffmpeg`.

## Make a video

```
cd tools/hf
python3 render.py ../../comic/scripts/06-great-stink.md ../stories/06.py ../../comic/06-great-stink.mp4
```

Add `--preview` to save one still per shot instead of a video.

## Scene files

Each file in `tools/stories/` has a `CAST` (who the characters are) and one `ROWS` entry per table row in the script: the background, the characters with their faces and poses, and any props. The narration, date tags, sound words, speech bubbles, big text and the closing question all come from the script itself.
