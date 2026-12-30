# Historically Feral — 40 new long-form episodes

Unpublished production queue, started December 30, 2026. These are **new** episodes, not replacements for the existing 22 long entries. The 161-item Shorts tracker and 22-item long catalog were checked for story-level overlap. Working titles are editorial pitches, not verified claims until research passes. Check current inventory again before scripting each episode, because Claude continues to make Shorts.

**Ownership:** ChatGPT produces long form. Claude continues Shorts only. No uploading, scheduling, deletion, or changes to existing posts. The owner must receive a playable preview for every completed episode before any publishing action. Target 8–12 minutes, longer only when the story warrants it. Female lead, male brief dry comic relief. Keep the original purple/blue studio and approved rig; historical cutaways must follow the established comic art direction. No new voice substitution. The approved WAVs remain authoritative; freshly synthesized speech needs multi-turn listening approval.

**Permanent voice reference approval (December 30, 2026):** Sable explicitly approved both exact recordings. Female: `tools/hf/voices/her.wav`, SHA-256 `7e116d045593af6f0cb9010b6aec642ae9a78228fed168f44be27ecb4d3081e3`. Male: `tools/hf/voices/him.wav`, SHA-256 `b3f1a5087aaa8090567e34cdf8cf70bedb9c543c704f1c81359aeb34b0b068f6`. Never replace, re-clone, retune, pitch-shift or change either reference without explicit owner authorization. This approves the reference recordings, not the rejected new opening synthesis. New speech production remains paused until an authorized consistent render path is available; no substitute voices.

**Owner rejected earlier host preview again (December 30, 2026):** male timbre changes. Neither source WAV has changed from the approved commit (verified Git blob IDs: female 92e32b4d91a10c30826f8b1c58d411f90214ed6f; male abf8c14796e8fe698774e651a8904fa947fcd76c). Existing legacy Pocket TTS code splits narration into sentences and selects among seeds by transcript similarity and duration; neither score validates speaker identity. This is a plausible cause of instability, not a verified attribution to the rejected preview. The production gate in VOICE_GATE.md and voice_gate.py is fail-closed; reference integrity alone cannot authorize narration. No new audio may be generated through a substitute provider or renderer to bypass the blocked speech request.

**Owner-approved long-form visual format (December 30, 2026):** The host mouth-movement playback with the two exact approved reference WAVs was accepted. Use the original 2D jointed comic rigs, thick outlines, expressive reenactments, animated geography, yellow word highlights, and the existing purple/blue studio. Open or return to the full duo deliberately; use animated circular portraits over story cutaways, with a magenta NARRATOR cue for her, cyan CO-HOST cue for him, and dimmed listener. Drive only the active mouth from its independent narration envelope; blink and react independently. Keep both host identities, positions, and source art fixed. The prior painted storyboard style is rejected, not an approved production style. This approval covers visual behavior and exact reference playback only; new episode speech remains gated. Use long-form `tale.py` as the primary animated historical scene renderer. No posting or scheduling changes.

**All 40 chapter animatics rendered (December 30, 2026):** 281 chapter directions have a topic-specific silent animatic layout. All 40 private 960×540, 12fps visual sketches decode successfully. See `COMIC_BOARD_STATUS.json`, `boards.txt` and `comic_batch.py`. These are chapter boards (rough visual proof), not final episodes or precise historic reconstructions. Final detailed story shots, measured narration/captions, and complete episode review remain pending. The narration gate remains blocked. Render private previews outside the repo with `python studio/long-production/comic_batch.py --output-dir /tmp/hf-comic-previews` (no speech generation). The private preview bundle is not published or stored in this repository.

| ID | Working title | Research subject | Status |
|---|---|---|---|
| HF-L023 | The Man Who Bought London Bridge and Moved It to Arizona | Robert McCulloch, 1831 bridge, 1968 sale and reconstruction | Researched script drafted; 42.71 s opening audition rejected for voice drift; exact references approved; final render pending |
| HF-L024 | The Cable That Connected Two Continents—Then Went Silent | 1858 transatlantic telegraph and 1866 durable connection | Researched script and visual plan drafted; voice production pending |
| HF-L025 | London Built a Railway Just for the Dead | London Necropolis Railway and cemetery logistics | Researched script and visual plan drafted; voice production pending |
| HF-L026 | The Ships That Raced Across the World for Tea | Great Tea Race of 1866 and clipper commerce | Researched script and visual plan drafted; voice production pending |
| HF-L027 | The Glass Palace That Was Bigger Than Anyone Expected | Crystal Palace and Great Exhibition of 1851 | Researched script and visual plan drafted; voice production pending |
| HF-L028 | The City That Made Its River Flow Backward | Chicago River reversal and sanitation | Researched script and visual plan drafted; voice production pending |
| HF-L029 | New York's Forgotten Air-Powered Subway | Alfred Ely Beach's demonstration tunnel | Researched script and visual plan drafted; voice production pending |
| HF-L030 | When Paris Sent Letters Through Underground Tubes | Paris pneumatic post | Researched script and visual plan drafted; voice production pending |
| HF-L031 | Why Australia Had Trains That Couldn't Cross State Lines | Railway gauge fragmentation and standardization | Researched script and visual plan drafted; voice production pending |
| HF-L032 | The Day Railroads Decided What Time It Was | Standard time and railway coordination | Researched script and visual plan drafted; voice production pending |
| HF-L033 | The Country That Skipped an Entire Friday | Samoa's 2011 international date line change | Researched script and visual plan drafted; voice production pending |
| HF-L034 | Why the French Tried to Give the Day Ten Hours | French revolutionary decimal time | Researched script and visual plan drafted; voice production pending |
| HF-L035 | The Moving Sidewalk That Amazed Paris in 1900 | 1900 Exposition moving walkway | Researched script and visual plan drafted; voice production pending |
| HF-L036 | The Box That Quietly Changed the Whole World | Malcolm McLean and intermodal containerization | Researched script and visual plan drafted; voice production pending |
| HF-L037 | Why a Tire Company Started Reviewing Restaurants | Origins and evolution of the Michelin Guide | Researched script and visual plan drafted; voice production pending |
| HF-L038 | The Woman Who Helped Build the Brooklyn Bridge | Emily Warren Roebling and the Brooklyn Bridge | Researched script and visual plan drafted; voice production pending |
| HF-L039 | The Ancient Machine That Calculated the Sky | Antikythera mechanism's discovery and interpretation | Researched script and visual plan drafted; voice production pending |
| HF-L040 | The Book Nobody Can Read | Voynich manuscript, dating and competing hypotheses | Researched script and visual plan drafted; voice production pending |
| HF-L041 | The Stone That Unlocked a Lost Writing System | Rosetta Stone and decipherment | Researched script and visual plan drafted; voice production pending |
| HF-L042 | She Circled the World While Disguised as a Man | Jeanne Baret and the Bougainville expedition | Researched script and visual plan drafted; voice production pending |
| HF-L043 | The Victorian Machine That Could Have Been a Computer | Babbage analytical engine and Ada Lovelace | Researched script and visual plan drafted; voice production pending |
| HF-L044 | The Planet Discovered With a Pencil | Neptune prediction, Adams and Le Verrier | Researched script and visual plan drafted; voice production pending |
| HF-L045 | The Woman Who Taught Astronomers to Measure the Universe | Henrietta Swan Leavitt and Cepheids | Researched script and visual plan drafted; voice production pending |
| HF-L046 | The Comet That Made People Buy Anti-Comet Pills | 1910 Halley's comet and public fears | Researched script and visual plan drafted; voice production pending |
| HF-L047 | The Island Europe Fought Over That Then Disappeared | Ferdinandea/Graham Island emergence and submergence | Researched script and visual plan drafted; voice production pending |
| HF-L048 | A New Island Appeared and Scientists Kept People Off It | Surtsey formation and ecological observation | Researched script and visual plan drafted; voice production pending |
| HF-L049 | How the Dutch Turned a Sea Into a Freshwater Lake | Afsluitdijk and Zuiderzee Works | Researched script and visual plan drafted; voice production pending |
| HF-L050 | The Nevada Town That Vanished Under a Reservoir | St. Thomas and Lake Mead | Researched script and visual plan drafted; voice production pending |
| HF-L051 | How Lisbon Rebuilt Itself After an Earthquake | 1755 natural disaster, planning and rebuilding | Researched script and visual plan drafted; voice production pending |
| HF-L052 | The Deal That Bought Alaska | Alaska Purchase, political and Indigenous context | Researched script and visual plan drafted; voice production pending |
| HF-L053 | The Spice Island and the Island That Became New York | Treaty of Breda; distinguish popular trade myth from actual treaty | Researched script and visual plan drafted; voice production pending |
| HF-L054 | Japan Built an Island to Control Foreign Trade | Dejima and Tokugawa-era trade restrictions | Researched script and visual plan drafted; voice production pending |
| HF-L055 | The Palace a Postman Built From Pebbles | Ferdinand Cheval and the Palais Idéal | Researched script and visual plan drafted; voice production pending |
| HF-L056 | The Fax Machine Was Invented Before the Telephone | Alexander Bain and early facsimile technology | Researched script and visual plan drafted; voice production pending |
| HF-L057 | The Man Who Filmed Motion—and Then Vanished | Louis Le Prince, documented disappearance, disputed claims | Researched script and visual plan drafted; voice production pending |
| HF-L058 | The World's Fair That Invented the Giant Ferris Wheel | 1893 Chicago World's Columbian Exposition | Researched script and visual plan drafted; voice production pending |
| HF-L059 | The Lost Underground City Beneath Cappadocia | Derinkuyu's archaeology and uncertainty | Researched script and visual plan drafted; voice production pending |
| HF-L060 | The Woman Who Cycled Around the World (Sort Of) | Annie Londonderry and her 1890s journey; reported wager unverified | Researched script and visual plan drafted; voice production pending |
| HF-L061 | The Ancient City Buried in Volcanic Ash Before Rome | Akrotiri on Thera and archaeological evidence | Researched script and visual plan drafted; voice production pending |
| HF-L062 | The Canal That Lifts Boats Over a Hill | Falkirk Wheel, Scotland, canal reconnection | Researched script and visual plan drafted; voice production pending |

## Definition of done per video
1. Recheck long and Short inventory, two independent reliable sources per factual storyline, claim notes and uncertainty labels.
2. Narration script, original studio/approved art and storyboard, chapter plan, thumbnail concept.
3. Multi-turn voice comparison; original female lead, same male timbre throughout. Do not substitute any voice. Stop on audible drift.
4. Render complete 16:9 MP4 with timed captions, verify audio, source callouts and motion; inspect the whole cut.
5. Provide private playable video, thumbnail, metadata, captions and sources. Record duration and QA/approval status. Only explicit owner authorization permits a later publishing action.
