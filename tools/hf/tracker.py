#!/usr/bin/env python3
"""Master list of every video on every app. Data: posting/tracker.json. Writes posting/TRACKER.md.
Before posting anything: only post a video on an app if its spot says "plan" or "missing"."""
import json, datetime as D, os, sys
R=os.path.join(os.path.dirname(__file__),'..','..','posting')
d=json.load(open(R+'/tracker.json'))
APPS=['tiktok','youtube','instagram','facebook']
def cell(x):
    if not x: return 'missing'
    return x
now=d['checked']
out=[f"# Every video, every app\n",f"Checked against the real lists in all four apps on {now}. Times are Central.",
"","**Rule: only post a video to an app if its spot says \"plan\" or \"missing\". After posting or scheduling, change the spot in `tracker.json`, run `python3 tools/hf/tracker.py`, and push.**","",
"- `live` = already posted. Never post it again.","- `set` = scheduled in the app for that day. Never post it again.","- `plan` = not in the app yet, but it has a day picked.","- `skip` = leave it out on purpose. The reason is in the notes.",""]
tot={a:{'live':0,'set':0,'plan':0,'skip':0,'missing':0} for a in APPS}
for v in d['videos']:
    for a in APPS: tot[a][cell(v.get(a)).split()[0]]+=1
out+=["| App | Live | Scheduled | Planned | Skip | Missing, no day yet |","|---|---|---|---|---|---|"]
for a in APPS: t=tot[a]; out.append(f"| {a.title()} | {t['live']} | {t['set']} | {t['plan']} | {t['skip']} | {t['missing']} |")
out+=["","| # | Video | TikTok | YouTube | Instagram | Facebook |","|---|---|---|---|---|---|"]
for v in d['videos']: out.append("| "+" | ".join([v['n'],v['title']]+[cell(v.get(a)) for a in APPS])+" |")
out+=["","## Notes",""]+["- "+x for x in d['notes']]
open(R+'/TRACKER.md','w').write("\n".join(out)+"\n")
print(tot)
