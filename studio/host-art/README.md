# Long-form host reference pack

These are the three new host illustrations from the saved creative session, resized/encoded as JPEG for repository delivery. Neutral and reaction artwork supply circular speaker badges in show.py and tale.py. Calm is an additional visual reference. The original moving character rigs remain in the videos; the icons overlay only long-form scenes. Set HF_HOST_ICONS=0 to disable the badges during a comparison. Shorts are unchanged.

The approved voice references are [her.wav](../../tools/hf/voices/her.wav) and [him.wav](../../tools/hf/voices/him.wav), extracted from the owner's approved original One Star female audition and latest Natural Voice Test male audition, respectively. The original female reference is unchanged; the old male take is superseded. Use Pocket TTS via the renderer (see [setup](../../tools/README.md)). The original Sound profiles are private to ChatGPT; the local engine uses reference audio and requires a listening comparison. Retired voice files are removed from the active tree.

No finished video or posting record was modified.

## VTuber-style upgrade
- `expressions.jpg`: original six-pose reference sheet, matching the approved magenta and blue host artwork (neutral, talking, surprised for each host). It supplies animated speaker portraits and an optional full-artwork PNGtuber presentation.
- `HF_HOST_STYLE=live` (default): long-form show/tale render existing character rigs continuously, enabling the previously unused expressive faces, independent blinks, gaze, nods, ear movement, hand poses and amplitude-driven mouth movement. `HF_HOST_STYLE=artwork` selects the illustrated cutout mode with smooth speech-driven face interpolation and body motion; `HF_HOST_STYLE=legacy` restores cached sprites for comparison. The document renderer also enables the expressive faces in live mode. Shorts are not changed.
- Voice audition direction: warm, mature, confident feminine storytelling; gentle, expressive and attentive male co-host. These are general-audience performance directions.
- Audition script: `python studio/preview_hosts.py female.wav male.wav preview.mp4 --style artwork` (or `--style live`), accepts mono 24kHz WAVs. It never posts anything. Lip movement uses audio amplitude, not phoneme alignment or motion capture.

## Smooth illustrated motion — December 29
The approved expression sheet is unchanged. Illustrated mode no longer switches whole poses at a speech threshold: it uses motion-compensated intermediate faces, isolated mouth transitions, eased reactions, continuous breathing and head sway. Badges use the same interpolation. Install opencv-python-headless with the other renderer dependencies. Use HF_HOST_STYLE=artwork for the 30 fps illustrated long-form master; the live rig remains available for genuinely independent blinking and gestures. This is still speech-amplitude animation rather than a phoneme-aligned puppet, and the original raster art limits source detail. Preview at full HD before making an episode. Do not publish test clips.
