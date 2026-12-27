# How to add reels to Instagram's schedule

**First, every time: do [CHECK-TRENDS-FIRST.md](CHECK-TRENDS-FIRST.md), then pick the hashtags.**

The owner approved scheduling the rows in `instagram-queue.md`, on @historically_feral and the Historically Feral Facebook Page, only with Meta Business Suite.

Rules
- Never delete, edit, repost, boost or promote anything. Never spend money. Never write "AI" in a post.
- Don't connect or switch accounts. The page must show historically_feral. If it doesn't, stop and tell the owner.
- Dates can be about 4 weeks ahead at most. 7 old copies are in Drafts. Leave them there.

Facebook: new videos go to both. Leave both boxes ticked under "Post to". See facebook-queue.md.

Steps (Facebook and Instagram together)
1. Read TRACKER.md. Work only on videos that say "plan" under Instagram or Facebook, soonest date first. Their file, caption, poll, day and time are in ig-fb-posts.json ("repo" is where the video is; copy it to your outputs folder first).
2. In the owner's Chrome, open your own tab at https://business.facebook.com/latest/posts/scheduled_posts?asset_id=1520959667770817&business_id=2483854785484051 and read what is already waiting (the table scrolls inside itself). If a video is already there or already published, mark it "set" and skip it.
3. Open https://business.facebook.com/latest/reels_composer/?asset_id=1520959667770817&business_id=2483854785484051 and wait 8 seconds. Run tools/hf/reel_helper.js in the page with that video's entry, then follow the steps written at the top of that file. Upload one video per call.
4. "Post to" must show both Historically Feral and historically_feral (46 is Facebook only).
5. If an upload stays at 0%, that is Facebook's temporary limit. Stop for this run. Don't keep trying.
6. "Day not allowed yet" means the date is too far ahead. Leave it for a later run.
7. At the end, read the scheduled list again: no doubles, right days and times.

If something looks wrong (signed out, a CAPTCHA, a warning, an unknown pop-up), stop and tell the owner in one line.

After scheduling, change "plan" to "set" for that video in tracker.json, run `python3 tools/hf/tracker.py`, commit and push.
