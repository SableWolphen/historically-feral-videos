# Long-form host reference pack

These are the three new host illustrations from the saved creative session, resized/encoded as JPEG for repository delivery. Neutral and reaction artwork supply circular speaker badges in show.py and tale.py. Calm is an additional visual reference. The original moving character rigs remain in the videos; the icons overlay only long-form scenes. Set HF_HOST_ICONS=0 to disable the badges during a comparison. Shorts are unchanged.

The approved voice references are [her.wav](../../tools/hf/voices/her.wav) and [him.wav](../../tools/hf/voices/him.wav), extracted from the owner's approved original One Star female audition and latest Natural Voice Test male audition, respectively. The original female reference is unchanged; the old male take is superseded. Use Pocket TTS via the renderer (see [setup](../../tools/README.md)). The original Sound profiles are private to ChatGPT; the local engine uses reference audio and requires a listening comparison. Retired voice files are removed from the active tree.

No finished video or posting record was modified.

## VTuber-style upgrade
- `expressions.jpg`: original six-pose reference sheet, matching the approved magenta and blue host artwork (neutral, talking, surprised for each host). It supplies animated speaker portraits and an optional full-artwork PNGtuber presentation.
- `HF_HOST_STYLE=live` (alternate): long-form show/tale render existing character rigs continuously, enabling the previously unused expressive faces, independent blinks, gaze, nods, ear movement, hand poses and amplitude-driven mouth movement. `HF_HOST_STYLE=artwork` selects the illustrated cutout mode with smooth speech-driven face interpolation and body motion; `HF_HOST_STYLE=legacy` restores cached sprites for comparison. The document renderer also enables the expressive faces in live mode. Shorts are not changed.
- Voice audition direction: warm, mature, confident feminine storytelling; gentle, expressive and attentive male co-host. These are general-audience performance directions.
- Audition script: `python studio/preview_hosts.py female.wav male.wav preview.mp4 --style expressive` (or `--style live`), accepts mono 24kHz WAVs. It never posts anything. Lip movement uses audio amplitude, not phoneme alignment or motion capture.

## Smooth illustrated motion — December 29
The approved expression sheet is unchanged. Illustrated mode no longer switches whole poses at a speech threshold: it uses motion-compensated intermediate faces, isolated mouth transitions, eased reactions, continuous breathing and head sway. Badges use the same interpolation. Install opencv-python-headless with the other renderer dependencies. The earlier HF_HOST_STYLE=artwork mode is available for comparison; the live rig remains available for genuinely independent blinking and gestures. This is still speech-amplitude animation rather than a phoneme-aligned puppet, and the original raster art limits source detail. Preview at full HD before making an episode. Do not publish test clips.

## Approved fixed-camera expressive duo — December 29

- `neutral-full.jpg`: the high-resolution 1536×1024 reference used by the calibrated mesh. Keep its dimensions and composition unchanged. `neutral.jpg` and `expressions.jpg` remain available for the earlier art renderer.
- `tools/hf/expressive_duo.py`: fixed speaker positions and scales, independently timed eyelids, local brow/eye/mouth mesh deformation, smoothly eased speaking/listening reactions, and subtle head leans. No whole-pose swaps or speaker-induced camera zooms. Mouths use isolated audio amplitude and not phonemes. Characters remain in view during two-host dialogue.
- `HF_HOST_STYLE=expressive` is the default in `show.py` and `tale.py`. Sustained `[two]` / `{two}` scenes use this rig; avoid changing scene merely when the speaker changes. Story maps, historical reenactments and intentional cutaways retain their existing layout. The older `artwork`, `live` and `legacy` alternatives are retained. Shorts remain untouched.
- Both hosts remain visible during dialogue without duplicated speaker badges. A male reaction during a story cutaway no longer causes an extra full-size pop-in in tale mode.
- The new local export is 1920×1080, 30 fps, CRF 18 by default. Keep existing posting records and outputs untouched.

### Private audition (no publishing)

```bash
python studio/check_approved_cast.py /tmp/hf-approved-cast
python studio/preview_hosts.py /tmp/hf-approved-cast/her.wav /tmp/hf-approved-cast/him.wav /tmp/hf-approved-cast/hosts.mp4 --style expressive
```

For a multi-turn test, render each dialogue line separately with the selected `her` or `him` voice and write a JSON timeline alongside the WAVs (mono 24 kHz, paths relative to the JSON file):

```json
[
  {"speaker":"her","wav":"her-01.wav","expression":"happy","gap":0.22},
  {"speaker":"him","wav":"him-01.wav","expression":"shock","gap":0.18},
  {"speaker":"her","wav":"her-02.wav","expression":"smug","gap":0.15}
]
```

```bash
python studio/preview_duo.py /tmp/dialogue/turns.json /tmp/dialogue/private.mp4
```

Supported emotions: neutral, happy, laugh, smug, shock, worried, sad, angry, determined and tired. Speaker order always starts with her; script the male as succinct comic relief. The preview accepts `--size 720p` for faster draft testing. For the production long script, use `H(happy): ...` and `M(shock): ...` inside one `[two]` or `{two}` view. Verify both the new voice synthesis and the facial expressions in context before rendering a full episode. No test videos are posted or stored in this public repo.

