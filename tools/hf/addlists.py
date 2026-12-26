"""Add new videos to every posting list.  python3 addlists.py START(YYYY-MM-DD) n1 n2 ...   two a day, best times. Reads the comic script for title, caption, tags and poll."""
import json, re, glob, datetime as D, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
IG = {0: [(12, 0), (19, 0)], 1: [(15, 0), (19, 0)], 2: [(12, 0), (18, 0)], 3: [(8, 0), (19, 0)], 4: [(12, 0), (21, 0)], 5: [(12, 0), (20, 0)], 6: [(12, 0), (20, 0)]}
t = json.load(open('posting/tracker.json')); p = json.load(open('posting/ig-fb-posts.json')); have = {v['n'] for v in t['videos']}; rows = []; d0 = D.date.fromisoformat(sys.argv[1])
for i, n in enumerate(sys.argv[2:]):
    assert n not in have, n; f = glob.glob(f'comic/scripts/{n}-*.md')[0]; s = open(f).read(); g = lambda k: re.search(r'\*\*' + k + r':\*\* (.*)', s).group(1).strip()
    d = d0 + D.timedelta(days=i // 2); slot = i % 2; h, m = IG[d.weekday()][slot]; h12 = h % 12 or 12; ap = 'AM' if h < 12 else 'PM'; slug = f.split('/')[-1][:-3]; q, a, b = g('Poll').split(' / '); cap = f"{g('Title')} {g('Caption')} {g('Hashtags')}"; day = f"{d:%b} {d.day}"; early = '10' if d.weekday() > 4 else '11'
    t['videos'].append(dict(n=n, title=slug.split('-', 1)[1].replace('-', ' '), tiktok=f"plan {day} {early + 'AM' if slot == 0 else '7PM'}", youtube=f"plan {day}", instagram=f"plan {day}", facebook=f"plan {day}"))
    p[n] = dict(file=slug + '.mp4', cap=cap.replace('#furrytok', '#furryart'), q=q, a=a, b=b, day=f"{d.day} {d:%B} {d.year}", short=f"{d:%b} {d.day}, {d.year}|{h12}|{m}|{ap}", keys=f"{h12:02d}{m:02d}{ap[0]}", repo=f"comic/{slug}.mp4")
    rows.append(f"| waiting | comic/{slug}.mp4 | {day}, {d.year} | {early + ':00 AM' if slot == 0 else '7:00 PM'} | {cap} |")
json.dump(t, open('posting/tracker.json', 'w'), indent=1, ensure_ascii=False); json.dump(p, open('posting/ig-fb-posts.json', 'w'), indent=1, ensure_ascii=False); open('posting/tiktok-queue.md', 'a').write("\n".join(rows) + "\n"); print(len(rows), rows[0][:90], '...', rows[-1][:90])
