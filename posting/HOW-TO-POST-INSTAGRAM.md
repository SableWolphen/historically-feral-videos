# How to add reels to Instagram's schedule

**First, every time: do [CHECK-TRENDS-FIRST.md](CHECK-TRENDS-FIRST.md), then pick the hashtags.**

The owner approved scheduling the rows in `instagram-queue.md`, on @historically_feral and the Historically Feral Facebook Page, only with Meta Business Suite.

Rules
- Never delete, repost, boost or promote anything. Owner approval permits changing only future date/time in place; preserve ID, caption and poll. If unavailable, keep the post intact and record the blocker. Never spend money. Never write "AI" in a post.
- Don't connect or switch accounts. The page must show historically_feral. If it doesn't, stop and tell the owner.
- Dates can be about 4 weeks ahead at most. 7 old copies are in Drafts. Leave them there.

Facebook and Instagram use staggered, separate approved times in POSTING-TIMES.md; schedule a corresponding Reel for each destination independently. Check for existing counterparts first and never duplicate a post.

Steps (Facebook and Instagram together)
1. Read TRACKER.md. Work only on videos that say "plan" under Instagram or Facebook, soonest date first. Their file, caption and poll are in ig-fb-posts.json; date and time there are legacy, use POSTING-TIMES.md ("repo" is where the video is; copy it to your outputs folder first).
2. In the owner's Chrome, open your own tab at https://business.facebook.com/latest/posts/scheduled_posts?asset_id=1520959667770817&business_id=2483854785484051 and read what is already waiting (the table scrolls inside itself). If a video is already there or already published, mark it "set" and skip it.
3. Open https://business.facebook.com/latest/reels_composer/?asset_id=1520959667770817&business_id=2483854785484051 and wait 8 seconds. Run tools/hf/reel_helper.js in the page with that video's entry, then follow the steps written at the top of that file. Upload one video per call.
4. "Post to" must show the intended destination only, unless separate per-destination times can be set. Check for a counterpart before scheduling.
5. If an upload stays at 0%, that is Facebook's temporary limit. Stop for this run. Don't keep trying.
6. "Day not allowed yet" means the date is too far ahead. Leave it for a later run.
7. At the end, read the scheduled list again: no doubles, right days and times.

If something looks wrong (signed out, a CAPTCHA, a warning, an unknown pop-up), stop and tell the owner in one line.

After scheduling, change "plan" to "set" for that video in tracker.json, run `python3 tools/hf/tracker.py`, commit and push.
