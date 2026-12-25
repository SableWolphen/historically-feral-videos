# Historically Feral video tools

Code that makes the comic videos from a script in `comic/scripts/` and a scene file in `tools/stories/`. Everything here is free to use.

## What it does

Everything is drawn in the look of comic videos 01 to 05 and moves on every frame.

A scene file with `STYLE = 'painted'` uses `hf/paint.py` instead: airbrushed shading, layered fur and painted backgrounds.

- **Characters:** `hf/rig.py` draws the furry characters (head, eyes, ears, fur, clothes, hats, arms and paws) and animates breathing, blinking, gestures and tails.
- **Animals:** `hf/animals.py` draws horses, elephants, giraffes and birds.
- **Scenes:** `hf/scene.py` draws backgrounds, props, captions, date tags, sound words and speech bubbles. `hf/draw.py` has the shape helpers and held items.
- **Maps:** `hf/maps.py` draws real coastlines from Natural Earth (public domain) stored in `data/`.
- **Voice:** `hf/voice.py` reads the narration with Kokoro, a free voice model that runs on your own computer (voice `af_heart`), with a list of how to say hard names.
- **Sound:** `hf/music.py` makes the music and sound effects from scratch, so there's nothing to license.
- **Video:** `hf/render.py` puts it together: 1080x1920, 30 fps, at least 62 seconds.

## Set up once

```
python3 -m pip install pycairo kokoro-onnx soundfile numpy
mkdir -p ~/tts && cd ~/tts
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

Install the fonts Bangers and Comic Relief (both free from Google Fonts). Set `HF_KOKORO` and `HF_VOICES` to the two files' paths if they aren't in `/home/claude/tts`. You also need `ffmpeg`.

## Make a video

```
cd tools/hf
python3 render.py ../../comic/scripts/06-great-stink.md ../stories/06.py ../../comic/06-great-stink.mp4
```

Add `--preview` to save one still per shot instead of a video.

## Stronger openings

Add a `- **Hook:** short headline` line under the title in a script. The video then opens with that headline from the first frame, cuts more often, has no silence at the end, asks the closing question out loud and asks people to follow. Length stays at 61 seconds or more.

## Scene files

Each file in `tools/stories/` has a `CAST` (who the characters are) and one `ROWS` entry per table row in the script: the background, the characters with their faces and poses, and any props. The narration, date tags, sound words, speech bubbles, big text and the closing question all come from the script itself.
