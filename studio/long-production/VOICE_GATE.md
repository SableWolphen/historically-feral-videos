# Long form voice gate
Status: BLOCKED. Existing host preview rejected by owner due to male voice drift. Do not treat approved reference recordings as approval of newly synthesized dialogue.

## Observed code
- tools/hf/voice.py splits rows into individual sentences and sometimes smaller pieces for pauses.
- tools/hf/natural.py tries up to five random seeds and chooses based on transcript edit distance and excessive duration. It does not score speaker identity. This can plausibly introduce sentence-to-sentence changes.
- tools/hf/long.py is a legacy countdown renderer, not the new two-host production pipeline. Do not run it as a shortcut for these episodes.
- Both WAV Git blob identities match the reference-approval commit, so replacing the recordings would address the wrong problem. The prior preview has not been forensically traced to the legacy pipeline.
- New speech request was blocked; do not retry it, rephrase it, or switch providers to bypass this.

## Acceptance
Only use the exact reference WAVs with the recorded SHA-256s. Stop whenever speech generation is blocked or a listener hears voice drift. No final render, media publication or schedule change. A future authorized production path must preserve speaker assignments and pass multi-turn voiced playback comparison by the owner. Automated integrity checks are necessary but do not certify a speaker's identity. Do not use synthetic speech that merely resembles the approved reference. Compare beginning, middle and end, without music obscuring voices; preserve full audio of approved audition. Record exact generated-audio hashes, owner acceptance, pipeline version and speaker assignments before a long render.

Run from repository root: `python3 studio/long-production/voice_gate.py`. This intentionally returns nonzero even with matching reference files while speech generation remains blocked.

## Verified reference-only studio playback
The private 25.13-second H.264/AAC reference playback was built from both complete approved WAVs, with 0.4 seconds of silence between and after them. The assembled PCM master was compared against each original sample array, and both arrays were identical. Normal AAC export encodes the master for playback, not voice transformation. Full MP4 decoded without errors. The fixed camera and existing host art were used. This verifies reference playback only; it contains no newly generated speech and cannot approve an episode.

The older local preview renderer demo-long/render_host.py used a separate 18-second male audio source, not the approved 8.28-second male reference. This explains why reference-only playback must load both voice files explicitly, although it does not establish the cause of all previous synthesis drift.

Run `python3 studio/long-production/reference_playback.py --verify-only` to check exact reference hashes and assembly. For a private visual reference clip, run with `--output-dir /some/fresh/private/directory` outside the repository. This tool is deliberately limited to playing the original clips; it cannot synthesize dialogue, approve final narration or alter schedules.
