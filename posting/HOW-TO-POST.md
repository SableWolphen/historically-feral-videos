# How to add videos to TikTok's schedule

**First, every time: do [CHECK-TRENDS-FIRST.md](CHECK-TRENDS-FIRST.md), then pick the hashtags.**

The owner approved posting the videos in `tiktok-queue.md` at the current slots in POSTING-TIMES.md. Only those, only on @historicallyferal, only with TikTok's own scheduler.

Rules
- Never delete, repost or promote anything. Owner approval permits changing only future scheduled short-form dates/times in place to the new calendar. Preserve IDs and all other metadata. If unavailable, keep the post intact and record the blocker. Never reply to comments. Never spend money.
- Never write "AI" in a post. Leave every other setting as it is.
- TikTok holds at most 50 waiting posts and takes dates up to 30 days ahead. Stop when either limit is reached.
- Five posts per week, one per weekday. Times in posting-times.json are Central; verify actual Studio timezone.

Steps
1. In the owner's Chrome, open your own tab at https://www.tiktok.com/tiktokstudio/content. Scroll the whole list and write down every waiting and live post (title, date, time). If a video in the queue is already there, mark its row "scheduled" and skip it.
2. Free spots = 50 minus the waiting posts. If a queue date has passed or is taken, use the next free approved weekday slot within the actual scheduling horizon.
3. For each free spot: open https://www.tiktok.com/tiktokstudio/upload, wait for the page, find the "Select video" file input and upload the file (all are under 10 MB). Do not click the upload button.
4. Wait for the upload to finish. Clear the caption box, type the caption without its hashtags, then type each hashtag and pick it from the list so it turns into a real tag.
5. Under "When to post" choose Schedule, set the date and time, and read both back before going on.
6. Press Schedule and wait for the content list. Check that the post is there with the right date and time.
7. After the last one, read the list again: no doubles, 50 or fewer waiting. Mark the rows, commit and push.

If anything looks wrong (signed out, a CAPTCHA, a warning about the account, an unknown pop-up), stop and tell the owner in one line.

Before posting, check TRACKER.md: only post a video if that app does not already say "live" or "set". After scheduling, change "plan" to "set" for that video in posting/tracker.json, run `python3 tools/hf/tracker.py`, commit and push.
