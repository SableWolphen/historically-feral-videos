# Historically Feral Studio

Offline, read-only development tools. Keeps original comic rendering and existing publishing queues unchanged. Requires Python 3.10+; FFmpeg with ffprobe for media commands. Run from the repository root.

```sh
python3 studio/hf_studio.py doctor
python3 studio/hf_studio.py audit
python3 studio/hf_studio.py dashboard --output studio-dashboard.html
python3 -m unittest discover -s studio -v
```

Open the generated HTML in a browser. It includes all tracked Shorts, including unscheduled entries, and the long-form calendar. It is a snapshot, **not** live social data. Never use it as sole proof of a posting status.

- `research EVIDENCE.json`: checks evidence completeness, not whether a historical claim is actually true. Each claim requires two source excerpts from separate domains and human review; disputed claims require a qualification.
- `qa VIDEO.mp4 short|long`: duration, dimensions, FPS, codecs, size (Shorts), audio peak and silence checks. Human review of story, visuals, captions and narration remains necessary.
- `export INPUT OUTPUT short|long`: high-quality, padded delivery copy without cropping important art. QA may reject an oversized Short; no automatic destructive compression.
- `clip INPUT OUTPUT short START_SECONDS DURATION_SECONDS`: extracts a candidate clip, never posts it. Review its hook, context, captions, duration and duplicate status.
- `thumbnails INPUT DIRECTORY`: extracts three frame candidates. Add `--title "Truthful hook" --font /path/to/Bangers-Regular.ttf` for three different branded thumbnail layouts. Visually review each design; default font is DejaVu Sans Bold.
- `inventory [DIRECTORY]`: ranks local media assets by size without moving them.
- `metrics CSV`: compares imported results by platform and age in days. CSV headers: platform,age_days,views,retention_pct. No fabricated analytics.
- `recommend CANDIDATES.json`: rank supplied ideas by novelty, evidence readiness and seasonal relevance; not a live trend feed or predicted views. Array items contain title, optional seasonal_relevance and evidence (same structure as research).
- `monetization CSV`: import actual platform eligibility and revenue. CSV headers: platform,eligibility,revenue,currency,as_of. Missing revenue stays unknown; no inferred eligibility.
- `audit`: identifies exact duplicate IDs/titles and possible similar titles; semantic duplicates still require human review.

Evidence format: `{"story_id":"short:ID","reviewed_by":"reviewer","reviewed_at":"YYYY-MM-DD","claims":[{"claim":"claim text","status":"supported","sources":[{"url":"https://source.example/item","publisher":"publisher","excerpt":"relevant evidence"}]}]}`. Add a second independent source; this example intentionally fails review.

## Portable rendering

Use existing free dependencies from tools/README.md. Set HF_MODEL_DIR to the folder containing Pocket TTS and Whisper models. The approved `tools/hf/voices/her.wav` and `him.wav` references are fixed; do not override them. HF_ROOT defaults to the repository containing the tools. HF_WORK_ROOT defaults to an OS temporary directory; HF_DOC_WORK, HF_OUT, HF_TMP and HF_LEGACY_WORK override specific workspaces. HF_OPEN_INVENTORY points to the existing-opening input manifest. Opening splice jobs that require old renders/cache still require those original assets. Do not fabricate them.

For new Shorts, set HF_STRICT_SHORTS=1 to fail on insufficient narration instead of padding to length. Use the existing comic renderer, never a new visual style. Long-form narration uses explicit per-speaker voice selection: her at .97, him at 1.0 using the approved reference WAVs, as documented. Host sprite caches include cast configuration so stale art is not reused. The default expressive long-form two-shot keeps both high-resolution illustrated hosts visible with independent expression motion; speaker badges are omitted during that shot (see [host art](host-art/README.md)). The approved WAVs are speaker-isolated reference recordings. Full episode visual/audio verification is still required. Long renderers smooth separate voice amplitude tracks for mouth movement; this is not phoneme-level lip-sync.

## Safety and limitations

No credentials, live uploads, schedule edits, deletes or reposts. Dashboard metrics are repository-derived, not live. No automatic fact verification or monetization eligibility claims. Full render smoke tests require installed Cairo, fonts, Kokoro model assets, map data and the original soundfont/FluidSynth. Unit tests use a mocked TTS synthesizer and local silent video fixture, not a production video.

The Studio QA workflow runs the offline tests, syntax checks and dashboard generation on relevant changes. It does not render or publish production videos. Full production media and model weights are intentionally not required for CI.

For a visual smoke test (not a full episode), run `python3 studio/smoke_visuals.py short /tmp/hf-short.png` and `python3 studio/smoke_visuals.py long /tmp/hf-long.png`. These exercise the real art renderer without TTS or music. The only accepted IDs are her and him; Shorts always use her. The old environment voice overrides no longer select retired voices.

### VTuber-style host audition
See [the host art and audition instructions](host-art/README.md). The default long-form show/tale path is `HF_HOST_STYLE=expressive`, the fixed-camera illustrated two-host mode. `artwork`, `live`, and `legacy` remain comparison alternatives. Run the approved synthesis check and test with `preview_hosts.py --style expressive` or the ordered `preview_duo.py` timeline before rendering an episode. The approved cast is the only voice option. The illustrated preview produces 1920x1080 at 30 fps; the local high-quality master may be larger than the old compact render.

