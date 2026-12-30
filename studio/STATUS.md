# Implementation status — 2026-12-29

Verified locally:
- Short comic renderer visual preview generated (18 stills in the repeatable original comic rig smoke test, mock narration, fallback fonts) and a 1920x1080 long-host preview rendered and visually inspected. These are private fixture renders, not production episodes.
- Python compilation of retrieved renderer modules and Studio scripts.
- Ten passing tests: tracker audit, duplicates, research evidence, escaped dashboard, metrics, FFmpeg export/QA/thumbnails, voice isolation/cache, new portrait overlay, recommendations/monetization, isolated mouth motion and three branded thumbnail layouts.
- The host artwork drawn into a 1920x1080 test canvas with distinct reaction frames and active speaker rings. No Shorts artwork replaced.
- 161 tracked Short records (147 with platform entries and 14 without), 22 long-form records; no exact ID/title duplicates in the current tracker.
- Voice reference samples saved; exact synthesizer configuration for those samples is not known. Existing Kokoro IDs retained and made independent.
- Existing posting tracker contents were verified unchanged after the first implementation commit.

Remaining:
- A full Short and a full long-form render with actual model weights, original fonts and soundfont: blocked locally by missing assets and PyCairo/FluidSynth. Cairo-compatible badge smoke test is not an episode render.
- Confirm exact new voice IDs/model or reproducible synthesis recipe. Reference MP3s alone cannot produce arbitrary new speech.
- Full animated rig redesign, phoneme-level lip synchronization, historically sourced editorial review, editorial approval of thumbnail designs, live analytics and full media inventory/migration. Currently the tools implement screening, extraction, local import, and storage inventory—not historical truth verification or live metrics.
- Existing publishing queues are frozen. No upload, deletion, rescheduling or replacement.

## VTuber-style follow-up
- Added six new expression portraits for speaking and reaction badges and optional illustrated host mode, and continuous host acting for show/tale with independent gaze, blinks, listening nods, gestures and mouth opening. Existing comic Shorts are unchanged.
- 12 local unit tests passed; a 24fps private illustration-mode preview was rendered with two processed original voice reference clips. This is not a full episode, a motion-capture rig, or newly synthesized dialogue.
- Voice style candidate uses the existing Kokoro identities and optional pitch transformation. It is not the production default until the owner approves. The original model weights are still missing locally.

## Approved cast replacement — December 29, 2026
Owner approved the new One Star audition. Separate reference WAVs are installed, retired voice samples are removed from the active tree, and the renderer accepts only her/him. Twelve local unit tests passed including mocked synthesis routing and reference validation. Official Pocket TTS and Whisper model downloads succeeded. check_approved_cast.py generated new her (4.22 s) and him (4.08 s) lines passing the transcript checker. preview_hosts.py rendered an 8.67-second 960x540 24 fps private artwork-style video with both new speech tracks. A listening comparison to the owner-approved original Sound audition still remains; this is not a full episode. No existing episode or publishing record changed.

## Illustrated host movement — December 29, 2026
Replaced binary expression switching with 32-step motion-compensated face interpolation, stabilized neutral body during speech, eased timed reactions, and continuous head/idle motion. The illustrated show/tale master runs at 30 fps with high-quality CRF 18, with the old compact bitrate available explicitly. The original approved artwork, voices, Shorts and posting tracker are unchanged. All 13 unit tests passed, including the new intermediate-motion and isolated mouth-track tests. A private 259-frame, 1920x1080, 30 fps, 8.63-second preview rendered and decoded successfully using the same previously synthesized dialogue. Sample frames were inspected. This is pose interpolation, not a fully layered facial rig; a complete episode and viewer motion review remain unverified.

## Final voice selection — December 29, 2026
The original female reference is unchanged by Git blob identity. The male reference now comes from the owner-approved Natural Voice Test, isolated and converted to 24 kHz mono PCM (9.62 seconds). Both retain the same fictional speaker identities. No renderer code or scheduling files were changed. The new voice reference format and local audio decoding were checked; the full offline unit suite and a fresh Pocket TTS listening test were not run in this environment (required dependencies and model weights unavailable). Studio QA is the existing automated test gate. Do not claim synthesized voice parity until the private comparison passes.

## Fixed-camera expressive long-form integration — December 29, 2026

- Added high-resolution calibrated host art, reusable local face-mesh animation and an ordered dialogue preview tool. `expressive` is now the default for show/tale; two-host conversation shots keep both people in fixed framing at 30 fps. Historical scene cutaways and the existing Shorts artwork/voice pipeline are unchanged.
- Verified 17 local tests discovered: 13 passed, 4 skipped because Cairo, OpenCV and soundfile dependencies are unavailable in this workspace. New tests validate exact approved voice file hashes, fixed actor framing, isolated mouth movement, reaction easing, arbitrary timeline validation and a real 720p 30 fps encoded preview; existing studio export now defaults to 1080p 30 fps while accepting legacy 24 fps long exports in the QA check.
- Compiled the changed Python modules and rendered/decoded a 4.62-second 1920×1080 30 fps H.264/AAC private proof using excerpts of the two approved voice reference WAVs. Inspected a frame. This does not test fresh Pocket TTS dialogue or full-episode show/tale rendering; run the installed-model audition and full visual/audio QA before producing a new episode. Studio QA also exercises the actual show two-host route when dependencies are present.
- No video file, platform upload or scheduled post was changed.


## Production split and voice reference update — December 30, 2026
Owner approved the restrained Male Consistency Test. The active male reference is an 8.28-second excerpt converted to mono 24 kHz PCM with fixed level adjustment, no pitch modification; the original female reference is byte-identical. Claude owns Shorts (female only, established comic style); ChatGPT owns long form (both hosts, original purple-and-blue studio). Multi-turn voice consistency and a playable owner preview are required before long-form release. Reference identity and audio format are verified; fresh Pocket TTS speaker parity remains unverified because the model dependencies are unavailable here. No finished episodes, publishing records or schedules changed.
Local staged studio tests: 13 passed, 4 skipped (optional Cairo/OpenCV/audio dependencies unavailable), including all four expressive-duo tests and the fixed voice-hash check.
