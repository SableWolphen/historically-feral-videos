# Historically Feral: how to make our videos

For ChatGPT, or anyone picking up the work. Read this whole page first. Last updated December 30, 2026.

**Production split:** Claude creates Shorts with the original Shorts narrator (`shorts`) and comic style. ChatGPT creates long-form episodes with both approved hosts in their original purple-and-blue studio. Every long-form video and any voice or animation change requires a playable owner preview. No changes to existing posts or schedules without explicit authorization.

**What it is:** true, weird history told as short cartoons. Every person is a dressed-up animal. One narrator, one theme song, big words on screen.

## 1. Voices (owner-approved December 30, 2026)

Listen to the Shorts narrator: [sample](voices/shorts-narrator.mp3). **Shorts narrator (owner decision, December 30, 2026, replaces every earlier note about Shorts):** every Short uses the original narrator from our finished Shorts, render ID `shorts` (Kokoro `af_heart`). Do not use `her` or `him` in Shorts; the owner listened to copies of `her` and turned them down for Shorts. Long videos are unchanged: `her` and `him` only.

For long videos, only the approved original female voice and the male voice from the approved Male Consistency Test (December 30) are authorized. The female remains the original One Star recording; the latest male reference supersedes the earlier male take.

| Role | Render ID | Reference | Direction |
|---|---|---|---|
| **Narrator of every Short** | shorts | [sample](voices/shorts-narrator.mp3) | clear, warm, steady; the same voice as all our finished Shorts |
| Female long host | her | [her.wav](../tools/hf/voices/her.wav) | mature, feminine, confident, warm, teasing; leads the story |
| Male long host | him | [him.wav](../tools/hf/voices/him.wav) | restrained conversational register, dry humor and natural pauses; no exaggerated pitch or character voicing |

The reference WAVs are isolated excerpts from the actual approved recordings. Keep her.wav unchanged; him.wav is an 8.28-second mono excerpt of the approved Male Consistency Test, without pitch modification. Long videos begin with her and use him only for brief comedic reactions, not alternating narration. For Shorts, use `shorts` alone. Write as a conversation, not an announcer read; avoid uniform timing and exaggerated inflections. For long videos, use the existing free Pocket TTS renderer with these references. It reproduces voices from audio, so its sound must be compared with the references on a new private test. The original Sound voices are private to the owner's ChatGPT workspace, and Claude does not automatically have their service access. Follow [setup and test](../tools/README.md). Never substitute an older voice if setup or synthesis fails. Female-only narration and original comic art remain mandatory for Shorts. For long form, use the approved wolf/husky art and fixed-camera expressive mode (`HF_HOST_STYLE=expressive`, now the show/tale default) in [the host pack](../studio/host-art/README.md). Retain the original purple-and-blue studio background (no replacement art). Generate a private multi-turn two-host audition first and obtain owner approval for each long-form video. The historical picture and map cutaways may still change scenes intentionally.

**Song:** retain our own theme ([listen](voices/theme-song-30-seconds.mp3)). Hard-name pronunciations remain in [voice.py](../tools/hf/voice.py).

## 2. How the artwork looks

![Real frames](art/00-real-frames-from-our-videos.jpg)

- **Style:** clean 2D comic cartoon. Thick, dark, nearly black outlines (`#1c1518`, about 8 px on a 1080 px wide video), flat color with one soft shadow, a few fur marks on the cheeks, small jagged fur tufts.
- **Characters:** animal heads on human-shaped bodies, seen from the waist up and big in the frame. Head turned a little to the side, big round eyes, long snout, clothes from the right time and place.
- **Backgrounds:** simple flat scenes, or sunburst rays in red, gold or blue for shocks and jokes.
- **Always moving:** breathing, blinking, facial reactions and gestures. Shorts and historical cutaways may use slow camera pushes. Long-form host dialogue must keep both hosts in one steady wide shot, with no speaker-triggered zoom, entrances or repeated close-ups. Never a slideshow.
- **No comic panels, borders or frames.** One full-screen picture.
- **Everyone is clearly an adult** unless the true story is about a child. Nothing gory. It is for everyone.

| Sheet | What it shows |
|---|---|
| [Every animal](art/01-every-animal.png) | All 52, with exact colors in [animal-colors.json](art/animal-colors.json) |
| [Faces](art/02-faces.png) and [poses](art/03-poses.png) | The names used in the scene files |
| [Outfits](art/04-outfits.png) and [hats](art/05-hats.png) | The names used in the scene files |
| [Backgrounds](art/06-backgrounds.png) | The code for each one is on its label |
| [Long video hosts](art/07-long-video-hosts.png) | Blue husky (him), dark one (her). They have no names. Never in Shorts |
| [Words on screen](art/08-words-on-screen.png) | Opening claim, date tag, captions, sound words, bubbles |

A few older holiday videos use a softer painted look (`STYLE = 'painted'`). Leave those as they are.

**If you can only make still images,** describe the style like this, and attach the frames and sheets above:

> Clean 2D cartoon, full-screen vertical 9:16. A [animal] with a human-shaped body, wearing [clothes from the time], shown from the waist up and large in the frame. Thick near-black outlines, flat colors with one soft shadow, big round eyes, small jagged fur tufts, a few fur marks on the cheek. Simple flat background of [place]. Bold, funny, easy to read on a phone. No panels, no borders, no text.

Drawing with the code in `tools/hf/` is always better, because it matches exactly.

## 3. Words on screen

- **Fonts:** Bangers for big words, Comic Relief Bold for captions. Both are free on Google Fonts.
- **Colors:** white with a thick near-black outline. The last line of the opening claim is yellow `#ffcd3a`. In captions, the key word is yellow `#ffd03c`.
- **Opening claim:** top of the screen, from 160 px down to about 650 px on a 1080x1920 video.
- **Captions:** two to four words at a time, centered, about 80% of the way down.
- **Keep words clear of** the top 130 px (search bar), the right 150 px from halfway down (buttons) and the bottom 260 px (TikTok caption).

## 4. How every Short is built

1. **0 to 3 seconds:** the wildest true claim in one short sentence, with the same words huge on screen from the first frame, over the strongest picture. No "In the year", no map, no setup.
2. **The story:** start right after the claim. No silent wait. New picture every 2 to 3 seconds.
3. **The end:** ask one question on screen and out loud, then ask people to follow.
4. **Length:** more than 60 seconds. **If it comes out short, add more true story. Never add silence.**
5. **Size:** 1080x1920, 30 frames a second, under 10 MB.

**Scripts** are tables, one row per scene. Copy the format of [any script here](../new-openings/scripts/210-spy-cat.md).

**Captions:** one punchy line, then a question.
**Hashtags:** `#historytok #weirdhistory #funnyhistory #storytime`. On sad or dark stories use `#darkhistory` instead of `#funnyhistory`. Never `#furrytok`.

## 5. Rules that never change

- **Everything must be true.** Check at least two good sources and list them in the script. If historians argue about it, say so in the story.
- **Never post the same story twice on one app.** Check [TRACKER.md](../posting/TRACKER.md) first and update it after.
- **Never delete, repost or edit** anything already posted.
- **Never put anything about the owner** in a video, caption, reply or file here. This repo is public.
- Comments: follow [HOW-TO-REPLY.md](../posting/HOW-TO-REPLY.md). Posting: follow [HOW-TO-POST.md](../posting/HOW-TO-POST.md).
- Only free tools, unless the owner says yes first.

## 6. Making a video with our code

```
cd tools/hf
python3 render.py ../../comic/scripts/210-spy-cat.md ../stories/210.py out.mp4
python3 newopen.py 210 out-with-new-opening.mp4
```

- `render.py` makes a whole video from a script and a scene file.
- `newopen.py` swaps only the first seconds of a finished one. Its lines are in `newopen.txt`, and its scene picks are in `newopen_scenes.py`. It uses `/tmp/w/use.json`, a list of the finished video paths, so make that first.
- `newlines.py` adds one more scene to a finished video, with the voice, captions and song lined up.
- The code expects this repo at `/home/claude/hf`.
- Setup, fonts and voice files: [tools/README.md](../tools/README.md). You also need `fluidsynth` with the `fluid-soundfont-gm` sounds for the song, plus `scipy` and `mido`.

## 7. Where things stand

- **New openings:** all 149 were made on December 28, 2026. Scripts are in [new-openings/scripts](../new-openings/scripts). All 149 finished videos are in [new-openings](../new-openings) (four short versions are in `tight/`), with the approved Shorts narrator. They are not posted or scheduled. The owner hasn't decided when to switch the schedule over.
- **Extra story lines:** 23 of them needed one more line to stay over a minute. Those are done, and the scripts include them. The lines and scenes are in `tools/hf/newlines.py`, a good example of adding a scene to a finished video.
- **The schedules in the apps still use the old versions.** Don't change them without asking the owner.
- **Long videos:** see [the list](../comic/long/README.md) and [the schedule](../posting/LONG-SCHEDULE.md).


