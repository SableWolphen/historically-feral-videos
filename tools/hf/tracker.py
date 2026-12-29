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
import re as _r, glob as _g
def ltitle(n):
    f=_g.glob(os.path.join(R,'..','tools','long','scripts',n+'-*.txt'))[0]; return _r.search(r'(?m)^TITLE: (.*)',open(f,encoding='utf-8').read())[1], os.path.basename(f)[:-4]
def remade(n): return os.path.exists(os.path.join(R,'..','comic','long',ltitle(n)[1]+'.new'))
out+=["","## Long YouTube videos (YouTube only)","","Same rule: only upload one if its spot says \"plan\" **and** it is finished in the new style.","","| # | Video | YouTube | File finished? | Link |","|---|---|---|---|---|"]
out+=[f"| {v['n']} | {ltitle(v['n'])[0]} | {v['youtube']} | {'yes' if remade(v['n']) else 'not yet'} | {v.get('link','')} |" for v in d.get('long',[])]
out+=["","## Notes",""]+["- "+x for x in d['notes']]
open(R+'/TRACKER.md','w').write("\n".join(out)+"\n")
print(tot)

# ---- the front page of the repo: the same list, easy to read
import re, glob
ROOT=os.path.join(R,'..'); TODAY=(D.datetime.now(D.timezone.utc)-D.timedelta(hours=6)).date()
def title(v):
    if v['n']!='old':
        for f in glob.glob(f"{ROOT}/comic/scripts/{v['n']}-*.md"):
            m=re.search(r'\*\*Title:\*\* (.*)',open(f,encoding='utf-8').read())
            if m: return m.group(1).strip().replace('|','/')
    return v['title'][:1].upper()+v['title'][1:]
def when(x):
    m=re.search(r'(Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov) (\d+)',x or '')
    if not m: return None
    mo=D.datetime.strptime(m.group(1),'%b').month; return D.date(2026 if mo==12 else 2027,mo,int(m.group(2)))
def nice(x):
    x=cell(x); d=when(x); day=f"{d:%b} {d.day}" if d else ''; k=x.split()[0]
    if k=='live': return f"✅ {day}".strip()
    if k=='set': return f"📅 {day}" if d is None or d>=TODAY else f"🔎 {day}"
    if k=='plan': return f"⏳ {day}"
    return '➖' if k=='skip' else '❌'
key=lambda v: min([w for w in (when(v.get(a)) for a in APPS) if w] or [D.date(2099,1,1)])
vs=sorted(d['videos'],key=key); NAME=dict(tiktok='TikTok',youtube='YouTube',instagram='Instagram',facebook='Facebook')
o=["# Historically Feral: which video is where","",f"Last updated {TODAY:%B} {TODAY.day}, {TODAY.year}. It is updated every time something is uploaded or scheduled.","",
"✅ posted  ·  📅 scheduled in the app  ·  ⏳ planned, not loaded into the app yet  ·  🔎 its day has passed, not checked yet  ·  ➖ not going there on purpose  ·  ❌ missing","",
"| App | ✅ Posted | 📅 Scheduled | ⏳ Planned | ➖ Not going |","|---|---|---|---|---|"]
for a in APPS: t=tot[a]; o.append(f"| **{NAME[a]}** | {t['live']} | {t['set']} | {t['plan']} | {t['skip']} |")
o+=["","## Coming up in the next 7 days","","| Day | "+" | ".join(NAME[a] for a in APPS)+" |","|---|---|---|---|---|"]
for i in range(7):
    q=TODAY+D.timedelta(days=i); o.append(f"| **{q:%a %b} {q.day}** | "+" | ".join("<br>".join(('📅 ' if v[a].startswith('set') else '✅ ' if v[a].startswith('live') else '⏳ ')+title(v) for v in d['videos'] if when(v.get(a))==q) or 'nothing' for a in APPS)+" |")
lc=lambda v: ('✅ Posted ' if v['youtube'].startswith('live') else '📅 Uploaded and scheduled for ' if v['youtube'].startswith('set') else '⏳ Not uploaded yet, planned for ' if remade(v['n']) else '🛠️ Being made, planned for ')+re.sub(r'^\w+ ','',v['youtube'])
o+=["","## Long YouTube videos","","The documented default is Sunday at 9 AM Central (10 AM Eastern, 7 AM Pacific), on YouTube only; individual existing times are not changed. If it says 📅 or ✅ it is already on YouTube, so **never upload it again**.","","| # | Video | Where it is | Link |","|---|---|---|---|"]
o+=[f"| {v['n']} | {ltitle(v['n'])[0]} | {lc(v)} | {v.get('link','')} |" for v in d.get('long',[])]
o+=["","## Every Short","","| # | Video | TikTok | YouTube | Instagram | Facebook |","|---|---|---|---|---|---|"]
o+=[f"| {v['n']} | {title(v)} | "+" | ".join(nice(v.get(a)) for a in APPS)+" |" for v in vs]
o+=["","Exact times and rules: [posting/TRACKER.md](posting/TRACKER.md). This page is made by `tools/hf/tracker.py` from `posting/tracker.json`, so change that file and not this one.",""]
open(ROOT+'/README.md','w').write("\n".join(o))
