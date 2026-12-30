"""Read-only production audit and local media tools. No platform credentials or uploads."""
import argparse
import collections
import csv
import hashlib
import html
import importlib.util
import json
import math
import re
import shutil
import subprocess
import unicodedata
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlparse
from difflib import SequenceMatcher

ROOT = Path(__file__).resolve().parents[1]
PLATFORMS = ('tiktok', 'youtube', 'instagram', 'facebook')
PRESETS = {'short': (1080, 1920, 30), 'long': (1920, 1080, 30)}
def normalized(s):
    return ' '.join(re.findall(r'\w+', unicodedata.normalize('NFKC', s).casefold()))

def state(s):
    return {'live':'published', 'set':'scheduled','plan':'planned'}.get(s.split()[0].lower() if s else '', 'unknown')

def audit(data):
    rows = data['videos']; seen = {}; duplicates = []; titles = {}
    coverage = {p: collections.Counter() for p in PLATFORMS}
    for row in rows:
        id_ = str(row['n']); title = normalized(row['title'])
        if id_ in seen: duplicates.append({'kind':'ID','a':id_,'b':id_})
        seen[id_] = row
        if title in titles: duplicates.append({'kind':'exact title','a':titles[title],'b':id_})
        titles[title] = id_
        for p in PLATFORMS: coverage[p][state(row.get(p,''))] += 1
    near = []
    for i, a in enumerate(rows):
        for b in rows[i+1:]:
            x,y = normalized(a['title']),normalized(b['title'])
            if x != y and min(len(x),len(y)) >= 14 and SequenceMatcher(None,x,y).ratio() >= .82:
                near.append({'a':a['n'],'b':b['n'],'titles':[a['title'],b['title']]})
    return {'checked':data.get('checked'), 'shorts':len(rows), 'longs':len(data.get('long',[])), 'coverage':coverage,'duplicates':duplicates,'possible_duplicates':near}

def research_gate(record):
    """Check evidence completeness; never pretend URLs prove historical accuracy."""
    errors = []
    if not record.get('story_id'): errors.append('Missing story ID')
    claims = record.get('claims',[])
    if not claims: errors.append('No claim-level evidence')
    for i,c in enumerate(claims,1):
        domains = set()
        for s in c.get('sources',[]):
            u = urlparse(s.get('url',''))
            if u.scheme == 'https' and u.hostname and s.get('publisher') and s.get('excerpt'):
                domains.add(u.hostname.removeprefix('www.'))
        if len(domains)<2: errors.append(f'Claim {i}: two distinct source domains with excerpts required')
        if not c.get('claim'): errors.append(f'Claim {i}: empty claim')
        if c.get('status') not in ('supported','disputed'): errors.append(f'Claim {i}: unresolved')
        if c.get('status')=='disputed' and not c.get('qualification'): errors.append(f'Claim {i}: missing qualification')
    if not record.get('reviewed_by') or not record.get('reviewed_at'): errors.append('Human review not recorded')
    return errors

def probe(path):
    x = subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)],check=True,capture_output=True,text=True)
    return json.loads(x.stdout)

def media_gate(path, preset):
    p = probe(path); streams=p.get('streams',[]); v=next((s for s in streams if s['codec_type']=='video'),{}); a=next((s for s in streams if s['codec_type']=='audio'),{})
    w,h,fps=PRESETS[preset]; errors=[]
    dur=float(p['format'].get('duration',0))
    if (v.get('width'),v.get('height'))!=(w,h): errors.append('Incorrect dimensions')
    try: actual=float(Fraction(v.get('avg_frame_rate','0/1')))
    except (ValueError,ZeroDivisionError): actual=0
    if abs(actual-fps)>.1 and not (preset=='long' and abs(actual-24)<.1): errors.append('Incorrect frame rate')
    if v.get('codec_name')!='h264': errors.append('Expected H.264 video')
    if a.get('codec_name')!='aac': errors.append('Expected AAC audio')
    if preset=='short' and dur<=60: errors.append('Short must exceed 60 seconds, add factual narration rather than silence')
    if preset=='short' and Path(path).stat().st_size>=10_000_000: errors.append('Exceeds current 10 MB upload limit; make a separate delivery copy')
    if not math.isfinite(dur) or dur<=0: errors.append('Invalid duration')
    # Measure silence and peaks; music can mask speech gaps, so editorial speech review remains necessary.
    if a:
        check=subprocess.run(['ffmpeg','-hide_banner','-i',str(path),'-vn','-af','silencedetect=n=-45dB:d=1,volumedetect','-f','null','-'],capture_output=True,text=True,check=True)
        if 'silence_start:' in check.stderr and 'silence_end:' not in check.stderr: errors.append('Audio may be silent')
        peak=re.findall(r'max_volume:\s*([-\d.]+) dB',check.stderr)
        if peak and float(peak[-1])>=-.1: errors.append('Audio near clipping')
        audio={'peak_db':float(peak[-1]) if peak else None,'silence_events':check.stderr.count('silence_start:')}
        if audio['peak_db'] is not None and audio['peak_db']<-45: errors.append('Audio effectively silent')
    else: audio={}
    return {'path':str(path),'duration':dur,'dimensions':[v.get('width'),v.get('height')],'fps':actual,'audio':audio,'errors':errors,'pass':not errors}

def export(input_, output, preset, start=None, duration=None):
    if Path(input_).resolve()==Path(output).resolve() or Path(output).exists(): raise ValueError('Output must be a new file')
    w,h,fps=PRESETS[preset]
    if start is not None and (start<0 or not duration or duration<=0): raise ValueError('Invalid clip interval')
    cmd=['ffmpeg','-v','error','-n']
    if start is not None: cmd+=['-ss',str(start)]
    cmd+=['-i',str(input_)]
    if duration is not None: cmd+=['-t',str(duration)]
    cmd+=['-vf',f'scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps}','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',str(output)]
    subprocess.run(cmd,check=True)

def thumbnails(input_, folder):
    folder=Path(folder); folder.mkdir(parents=True,exist_ok=True)
    duration=float(probe(input_)['format']['duration'])
    for i,pct in enumerate((.12,.4,.72),1):
        subprocess.run(['ffmpeg','-v','error','-n','-ss',str(duration*pct),'-i',str(input_),'-frames:v','1','-vf','scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2',str(folder/f'candidate-{i}.jpg')],check=True)

def design_thumbnails(input_, folder, title, font_path=None):
    """Create three editable-title graphic concepts from original video frames."""
    import tempfile
    from PIL import Image, ImageFont, ImageDraw, ImageOps
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    if not title.strip(): raise ValueError('Title required')
    font_path=font_path or 'DejaVuSans-Bold.ttf'
    def text_layout(draw, maxw, maxh):
        words=title.upper().split()
        for size in range(92,23,-2):
            font=ImageFont.truetype(font_path,size);lines=[];line=''
            for word in words:
                trial=(line+' '+word).strip()
                if line and draw.textlength(trial,font=font)>maxw: lines.append(line);line=word
                else: line=trial
            if line: lines.append(line)
            if len(lines)*(size+9)<=maxh and all(draw.textlength(x,font=font)<=maxw for x in lines): return font,lines,size+9
        raise ValueError('Title too long; provide a shorter truthful hook')
    with tempfile.TemporaryDirectory() as tmp:
        thumbnails(input_,tmp)
        for i in (1,2,3):
            out=folder/f'design-{i}.jpg'
            if out.exists(): raise FileExistsError(out)
            frame=Image.open(Path(tmp)/f'candidate-{i}.jpg').convert('RGB')
            canvas=Image.new('RGB',(1280,720),'#211725')
            if i==2:
                canvas.paste(ImageOps.fit(frame,(740,720)),(540,0))
                d=ImageDraw.Draw(canvas); d.rectangle((0,0,555,720),fill='#211725');d.rectangle((0,0,12,720),fill='#ffcd3a')
                area=(40,68,470,540)
            else:
                canvas.paste(frame,(0,0));d=ImageDraw.Draw(canvas)
                if i==1: d.rectangle((0,470,1280,720),fill='#211725');area=(40,490,1200,204)
                else: d.rectangle((0,0,1280,230),fill='#211725');area=(40,25,1200,190)
            x,y,maxw,maxh=area; font,lines,gap=text_layout(d,maxw,maxh)
            y+=(maxh-gap*len(lines))//2
            for j,line in enumerate(lines):
                d.text((x,y+j*gap),line,font=font,fill='#ffcd3a' if j==len(lines)-1 else '#ffffff',stroke_width=1,stroke_fill='#211725')
            canvas.save(out,quality=93)

def inventory(root):
    out=[]
    for p in Path(root).rglob('*'):
        if p.is_file() and not p.is_symlink() and '.git' not in p.parts and p.suffix.lower() in ('.mp4','.mov','.wav','.mp3','.png','.jpg','.webp'):
            out.append({'path':str(p.relative_to(root)), 'bytes':p.stat().st_size})
    return sorted(out,key=lambda x:x['bytes'],reverse=True)

def metrics(file):
    groups=collections.defaultdict(list)
    with open(file,newline='',encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            platform=r['platform'].lower()
            if platform not in PLATFORMS: raise ValueError('Unknown platform')
            age=int(r['age_days']); views=int(r['views']); retention=float(r['retention_pct'])
            if age<0 or views<0 or not 0<=retention<=100: raise ValueError('Invalid analytics record')
            groups[(platform,age)].append((views,retention))
    return [{'platform':p,'age_days':age,'videos':len(v),'views':sum(x[0] for x in v),'average_retention_pct':round(sum(x[1] for x in v)/len(v),2)} for (p,age),v in sorted(groups.items())]

def recommend(candidates, tracker):
    """Score supplied ideas for editorial review, not predicted views."""
    known=[normalized(r['title']) for r in tracker['videos']]
    out=[]
    for row in candidates:
        title=normalized(row['title'])
        if not title: raise ValueError('Empty candidate title')
        novelty=1-max((SequenceMatcher(None,title,x).ratio() for x in known),default=0)
        errors=research_gate(row.get('evidence',{}))
        seasonal=bool(row.get('seasonal_relevance'))
        score=round(50*novelty+40*(not errors)+10*seasonal,1)
        out.append({'title':row['title'],'score':score,'possible_duplicate':novelty<.18,'evidence_errors':errors,'seasonal':seasonal})
    return sorted(out,key=lambda r:(r['possible_duplicate'], -r['score']))

def monetization(file):
    """Summarize user-imported platform eligibility and revenue; no inferred eligibility."""
    result=[]
    with open(file,newline='',encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            platform=row['platform'].lower(); status=row['eligibility'].lower()
            if platform not in PLATFORMS or status not in ('eligible','ineligible','pending','unknown'): raise ValueError('Invalid platform or eligibility')
            revenue=float(row['revenue']) if row.get('revenue','').strip() else None
            if revenue is not None and not math.isfinite(revenue): raise ValueError('Invalid revenue')
            currency=row.get('currency','').upper()
            if revenue is not None and not re.fullmatch('[A-Z]{3}',currency): raise ValueError('Currency required')
            if not row.get('as_of'): raise ValueError('Date required')
            result.append({'platform':platform,'eligibility':status,'revenue':revenue,'currency':currency or None,'as_of':row['as_of']})
    return result

def dashboard(data,out):
    report=audit(data); esc=html.escape
    tiles=''.join(f'<div class="tile"><b>{esc(p.title())}</b><strong>{counts["published"]+counts["scheduled"]}/{report["shorts"]}</strong><small>{counts["published"]} published · {counts["scheduled"]} scheduled · {counts["planned"]} planned · {counts["unknown"]} unknown</small></div>' for p,counts in report['coverage'].items())
    rows=''.join('<tr><td>'+esc(str(r['n']))+'</td><td>'+esc(r['title'])+'</td>'+''.join('<td>'+esc(r.get(p,'Not verified'))+'</td>' for p in PLATFORMS)+'</tr>' for r in data['videos'])
    longs=''.join('<tr><td>'+esc(str(r['n']))+'</td><td>'+esc(r.get('youtube','Not verified'))+'</td></tr>' for r in data.get('long',[]))
    Path(out).write_text(f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Historically Feral Studio</title><style>
*{{box-sizing:border-box}} body{{background:#211725;color:#fff3df;font:16px system-ui;margin:0}}main{{max-width:1340px;margin:auto;padding:24px}}h1{{font-size:clamp(28px,5vw,46px);margin:0;color:#ffcc58}}p,small{{color:#cbbdce}} .tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}}.tile{{border:1px solid #59445d;background:#322438;padding:16px;border-radius:12px;display:grid;gap:9px}}strong{{font-size:30px}}input{{width:100%;padding:12px;border-radius:8px;border:1px solid #8d7393;background:#322438;color:white}}section{{margin:24px 0}}.scroll{{overflow:auto}}table{{border-collapse:collapse;width:100%;font-size:14px}}td,th{{text-align:left;padding:12px;border-bottom:1px solid #59445d;white-space:nowrap}}th{{color:#ffcc58}}details{{padding:16px 0}}a{{color:#ffcc58}}</style><main><h1>Historically Feral Studio</h1><p>Read-only repository snapshot · checked {esc(str(report['checked']))} · live publishing disabled</p><div class="tiles">{tiles}</div><section><h2>Shorts · {report['shorts']}</h2><p>{len(report['duplicates'])} exact duplicate flags · {len(report['possible_duplicates'])} possible title matches (review required)</p><label for="search">Search stories</label><input id="search" type="search" placeholder="Title or story ID"><div class="scroll"><table id="stories"><thead><tr><th>ID</th><th>Story</th>{''.join('<th>'+p.title()+'</th>' for p in PLATFORMS)}</tr></thead><tbody>{rows}</tbody></table></div></section><details><summary>Long-form calendar · {report['longs']}</summary><table><thead><tr><th>ID</th><th>YouTube record</th></tr></thead><tbody>{longs}</tbody></table></details><section><h2>Production QA</h2><p>Use the CLI for claim evidence, exports, media validation, thumbnail candidates, asset inventory, analytics imports, story recommendations and monetization imports. No live metrics are connected.</p></section></main><script>document.getElementById('search').addEventListener('input',e=>{{const q=e.target.value.toLowerCase();document.querySelectorAll('#stories tbody tr').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q))}})</script></html>''',encoding='utf8')

def main():
    p=argparse.ArgumentParser(description=__doc__); c=p.add_subparsers(dest='cmd',required=True)
    for name in ('audit','dashboard'): a=c.add_parser(name); a.add_argument('--tracker',type=Path,default=ROOT/'posting/tracker.json'); a.add_argument('--output',type=Path,default=Path('studio-dashboard.html'))
    a=c.add_parser('research'); a.add_argument('record')
    a=c.add_parser('qa'); a.add_argument('video'); a.add_argument('preset',choices=PRESETS)
    for name in ('export','clip'):
        a=c.add_parser(name); a.add_argument('input'); a.add_argument('output'); a.add_argument('preset',choices=PRESETS)
        if name=='clip': a.add_argument('start',type=float); a.add_argument('duration',type=float)
    a=c.add_parser('thumbnails'); a.add_argument('video'); a.add_argument('folder'); a.add_argument('--title'); a.add_argument('--font')
    a=c.add_parser('inventory'); a.add_argument('root',type=Path,nargs='?',default=ROOT)
    a=c.add_parser('metrics'); a.add_argument('csv')
    a=c.add_parser('monetization'); a.add_argument('csv')
    a=c.add_parser('recommend'); a.add_argument('candidates',type=Path); a.add_argument('--tracker',type=Path,default=ROOT/'posting/tracker.json')
    a=c.add_parser('doctor')
    args=p.parse_args(); result=None
    if args.cmd in ('audit','dashboard'):
        data=json.loads(args.tracker.read_text())
        if args.cmd=='dashboard': dashboard(data,args.output); result={'output':str(args.output)}
        else: result=audit(data)
    elif args.cmd=='research':
        errors=research_gate(json.loads(Path(args.record).read_text())); result={'errors':errors,'pass':not errors}
    elif args.cmd=='qa': result=media_gate(args.video,args.preset)
    elif args.cmd in ('export','clip'): export(args.input,args.output,args.preset,getattr(args,'start',None),getattr(args,'duration',None)); result={'output':args.output,'review_required':True}
    elif args.cmd=='thumbnails':
        if args.title: design_thumbnails(args.video,args.folder,args.title,args.font)
        else: thumbnails(args.video,args.folder)
        result={'folder':args.folder,'review_required':True}
    elif args.cmd=='inventory': result=inventory(args.root)
    elif args.cmd=='metrics': result=metrics(args.csv)
    elif args.cmd=='monetization': result=monetization(args.csv)
    elif args.cmd=='recommend': result=recommend(json.loads(args.candidates.read_text()),json.loads(args.tracker.read_text()))
    elif args.cmd=='doctor':
        result={'commands':{x:bool(shutil.which(x)) for x in ('ffmpeg','ffprobe','fluidsynth','fc-match')},'modules':{x:importlib.util.find_spec(x) is not None for x in ('cairo','numpy','soundfile','PIL','scipy','mido','kokoro_onnx')}}
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 1 if isinstance(result,dict) and result.get('pass') is False else 0
if __name__=='__main__': raise SystemExit(main())

