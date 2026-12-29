# Long-form host reference pack

These are the three new host illustrations from the saved creative session, resized/encoded as JPEG for repository delivery. Neutral and reaction artwork supply circular speaker badges in show.py and tale.py. Calm is an additional visual reference. The original moving character rigs remain in the videos; the icons overlay only long-form scenes. Set HF_HOST_ICONS=0 to disable the badges during a comparison. Shorts are unchanged.

The two MP3 files are the saved voice test samples, preserved byte-for-byte for audition and comparison. They are **not** trainable Kokoro voice weights or a verified voice-model mapping. Current documented production voices remain af_heart (female) and am_puck (male). Do not claim the new samples match those voice IDs or generate new speech from the samples without a supported, approved voice configuration. Do not paste these test clips into finished narration.

No finished video or posting record was modified.

## VTuber-style upgrade
- `expressions.jpg`: original six-pose reference sheet, matching the approved magenta and blue host artwork (neutral, talking, surprised for each host). It supplies animated speaker portraits and an optional full-artwork PNGtuber presentation.
- `HF_HOST_STYLE=live` (default): long-form show/tale render existing character rigs continuously, enabling the previously unused expressive faces, independent blinks, gaze, nods, ear movement, hand poses and amplitude-driven mouth movement. `HF_HOST_STYLE=artwork` selects the illustrated cutout mode with speech-driven pose switching and bob; `HF_HOST_STYLE=legacy` restores cached sprites for comparison. The document renderer also enables the expressive faces in live mode. Shorts are not changed.
- Voice audition direction: warm, mature, confident feminine storytelling; gentle, expressive and attentive male co-host. These are general-audience performance directions.
- `HF_VOICE_STYLE=audition HF_SPEED=.94 HF_HER_LONG_SPEED=.94 HF_HIM_LONG_SPEED=.97` enables a **candidate** for newly synthesized lines using the same existing approved Kokoro IDs: female pitch .955, male pitch 1.055 (FFmpeg rubberband, formants preserved). This is opt-in, not a newly approved identity. The reference auditions were made by applying the same pitch ratios and tempo changes to the existing documented Kokoro speech clips; they are not new synthesized dialogue. Production rendering still requires actual model weights.
- Audition script: `python studio/preview_hosts.py female.wav male.wav preview.mp4 --style artwork` (or `--style live`), accepts mono 24kHz WAVs. It never posts anything. Lip movement uses audio amplitude, not phoneme alignment or motion capture.
