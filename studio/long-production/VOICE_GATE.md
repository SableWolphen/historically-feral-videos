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
