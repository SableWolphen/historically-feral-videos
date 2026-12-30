# Historically Feral video tools

Code that makes the comic videos from a script in `comic/scripts/` and a scene file in `tools/stories/`. Everything here is free to use.

## What it does

Everything is drawn in the look of comic videos 01 to 05 and moves on every frame.

A scene file with `STYLE = 'painted'` uses `hf/paint.py` instead: airbrushed shading, layered fur and painted backgrounds.

- **Characters:** `hf/rig.py` draws the furry characters (head, eyes, ears, fur, clothes, hats, arms and paws) and animates breathing, blinking, gestures and tails.
- **Animals:** `hf/animals.py` draws horses, elephants, giraffes and birds.
- **Scenes:** `hf/scene.py` draws backgrounds, props, captions, date tags, sound words and speech bubbles. `hf/draw.py` has the shape helpers and held items.
- **Maps:** `hf/maps.py` draws real coastlines from Natural Earth (public domain) stored in `data/`.
- **Voice:** `hf/voice.py` reads Shorts with the original narrator (`shorts`, free Kokoro `af_heart`, the default) and long videos with free Pocket TTS using the two approved speech reference files, with a list of how to say hard names.
- **Sound:** `hf/music.py` makes the music and sound effects from scratch, so there's nothing to license.
- **Video:** `hf/render.py` puts it together: 1080x1920, 30 fps, at least 62 seconds.

## Set up once

Reuse existing Pocket and Whisper models if present. Otherwise install the official free model packages:

```bash
python3 -m pip install pycairo sherpa-onnx soundfile numpy scipy pillow mido opencv-python-headless
mkdir -p "$HOME/tts/whisper"
cd "$HOME/tts"
curl -fL -o pocket-model.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-pocket-tts-int8-2026-01-26.tar.bz2
tar -xjf pocket-model.tar.bz2
# Only if pocket does not already exist:
mv sherpa-onnx-pocket-tts-int8-2026-01-26 pocket
cd whisper
curl -fL -o whisper-model.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-tiny.en.tar.bz2
tar -xjf whisper-model.tar.bz2
```

See the [official Pocket TTS model instructions](https://k2-fsa.github.io/sherpa/onnx/tts/pocket.html) and [Whisper instructions](https://k2-fsa.github.io/sherpa/onnx/pretrained_models/whisper/tiny.en.html). Set `HF_MODEL_DIR` if models are elsewhere. The pocket directory contains lm_flow, lm_main, encoder, decoder, text_conditioner (ONNX, including int8 variants), vocab.json and token_scores.json. The Whisper subdirectory supplies the transcript checker. Install FFmpeg and the Bangers and Comic Relief fonts.

The Shorts narrator needs two more free files:

```bash
python3 -m pip install kokoro-onnx
mkdir -p /home/claude/tts && cd /home/claude/tts
curl -fLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -fLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

Set `HF_KOKORO` and `HF_VOICES` if those files are somewhere else.

For long videos, from the repo root, generate new speech and a two-host private test before producing an episode:

```bash
python studio/check_approved_cast.py /tmp/hf-approved-cast
python studio/preview_hosts.py /tmp/hf-approved-cast/her.wav /tmp/hf-approved-cast/him.wav /tmp/hf-approved-cast/hosts.mp4 --style expressive
```

Compare the newly synthesized lines against the approved her.wav (original female) and him.wav (December 30 approved male consistency audition) references. The male role is a responsive comedic co-host, not a second narrator; neither is used in Shorts, which use `shorts` only. Hold a conversational pitch center, accent and mic perspective across all male reactions; humor comes from writing, not dramatic vocal changes. Compare multiple male lines and the beginning, middle and end of the finished long episode. Stop on audible identity drift and show the owner a playable preview before release. Claude handles Shorts; ChatGPT handles long form, retaining the original purple-and-blue studio. If voices sound wrong or the check fails, stop and report; no alternate voice is permitted. Existing finished episodes and publishing queues remain intact. Use the default `HF_HOST_STYLE=expressive` for long show/tale: both hosts in one steady two-shot, independent local face meshes, listening reactions, staggered blinks, no speaker-triggered zooms or entrances. `artwork` and `live` remain alternatives. Shorts retain their original comic look. New long masters use separate audio envelopes and 30 fps 1080p CRF 18. For multi-turn speech and expression cues, see [the private audition timeline](../studio/host-art/README.md). Use the high-quality master locally; explicitly set HF_LONG_COMPACT=1 only when a smaller file is required (it can reduce detail).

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


