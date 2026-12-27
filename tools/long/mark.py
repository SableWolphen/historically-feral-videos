"""After a long video is scheduled or live on YouTube:  python3 tools/long/mark.py 03 set https://youtu.be/...   (or: 02 live)"""
import json, re, sys, subprocess as sp
n, st, *l = sys.argv[1:]; p = 'posting/tracker.json'; t = json.load(open(p)); v = [x for x in t['long'] if x['n'] == n][0]
v['youtube'] = st + ' ' + v['youtube'].split(' ', 1)[1]
if l: v['link'] = l[0]
json.dump(t, open(p, 'w'), ensure_ascii=False, indent=1); p = 'posting/LONG-SCHEDULE.md'; s = open(p).read()
s = re.sub(r'(?m)^(\|[^|]*\| ' + n + r' \|[^|]*\|[^|]*\| ).*\|$', lambda m: m[1] + f"**{'live' if st == 'live' else 'scheduled on YouTube'}** {v.get('link', '')} |", s); open(p, 'w').write(s)
sp.run('python3 tools/hf/tracker.py >/dev/null; timeout 250 python3 tools/long/finish.py; git add -A posting README.md comic/long tools; git commit -qm "Long video ' + n + ': ' + v['youtube'] + ' on YouTube"; git pull -q --rebase --autostash; git push -q origin HEAD:main; git status -sb | head -2', shell=True)
