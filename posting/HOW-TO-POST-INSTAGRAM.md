# How to add reels to Instagram's schedule

The owner approved scheduling the rows in `instagram-queue.md`, on @historically_feral and the Historically Feral Facebook Page, only with Meta Business Suite.

Rules
- Never delete, edit, repost, boost or promote anything. Never spend money. Never write "AI" in a post.
- Don't connect or switch accounts. The page must show historically_feral. If it doesn't, stop and tell the owner.
- Dates can be about 4 weeks ahead at most. 7 old copies are in Drafts. Leave them there.

Facebook: new videos go to both. Leave both boxes ticked under "Post to". See facebook-queue.md.

Steps
1. In the owner's Chrome, open your own tab at https://business.facebook.com/latest/posts/scheduled_posts?asset_id=1615800221605647&business_id=2483854785484051 and write down what is already waiting. Mark rows that are already there and skip them.
2. For each waiting row, open https://business.facebook.com/latest/reels_composer/?asset_id=1615800221605647&business_id=2483854785484051 and wait 8 seconds.
3. The file box only exists after "Add video" is clicked, and clicking opens a window you can't use. First run in the page: replace HTMLInputElement.prototype.click so a file input gets aria-label "hf video file" and is put at the top of the body instead of opening, then click "Add video". Find "hf video file" and upload the file to it (files are under 10 MB; copy them to your outputs folder first).
4. Remove that file input from the page. Click the caption box, type the caption, end with a space, click a blank spot to close the hashtag list.
5. Wait for 100%. Press Next, wait, press Next again, press "Schedule".
6. Turn on "Add a poll". Fill in the question and the two answers.
7. Click the date box and pick the day in the calendar (typing a date does not stick). Click the hour, type two digits; click the minutes, type 00; click AM/PM, type A or P. Read everything back.
8. Press the blue Schedule button. At the end, reload the list: no doubles, right dates and times. Mark rows "scheduled", commit and push.

If something looks wrong (signed out, a CAPTCHA, a warning, an unknown pop-up), stop and tell the owner in one line.

Before posting, check TRACKER.md: only post a video if that app does not already say "live" or "set". After scheduling, change "plan" to "set" for that video in posting/tracker.json, run `python3 tools/hf/tracker.py`, commit and push.
