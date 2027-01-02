"""Speech and caption timing, all free and local.
Shorts: 'shorts' = the original narrator (Kokoro, af_heart), owner-approved December 30, 2026. This is the default.
Long videos: 'her' and 'him' = the two approved hosts (Pocket TTS). Always pass these by name."""
import re, os, hashlib, json
from pathlib import Path
from functools import lru_cache
from paths import MODEL_DIR
import numpy as np
import soundfile as sf

SR = 24000
VOICE = 'shorts'
KOKORO = Path(os.environ.get('HF_KOKORO', '/home/claude/tts/kokoro-v1.0.onnx')); KOKORO_VOICES = Path(os.environ.get('HF_VOICES', '/home/claude/tts/voices-v1.0.bin'))
SPEED = float(os.environ.get('HF_SPEED', '0.96'))
REFERENCES = Path(__file__).resolve().parent / 'voices'

def check_voice(voice):
    if voice not in ('shorts','her','him'):
        raise ValueError(f'Voice {voice!r} is retired. Use shorts for Shorts, her or him for long videos.')
    return voice

def long_voices():
    return {'her':('her',float(os.getenv('HF_HER_LONG_SPEED','.97'))),
            'him':('him',float(os.getenv('HF_HIM_LONG_SPEED','1.0')))}

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'zero ten twenty thirty forty fifty sixty seventy eighty ninety'.split()

def say_int(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + say_int(n % 100))
    if n < 1000000: return say_int(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else ' ' + say_int(n % 1000))
    return say_int(n // 1000000) + ' million' + ('' if n % 1000000 == 0 else ' ' + say_int(n % 1000000))

def say_year(n):
    if 2000 <= n <= 2009: return 'two thousand' + ('' if n == 2000 else ' ' + ONES[n - 2000])
    hi, lo = divmod(n, 100)
    if lo == 0: return say_int(hi) + ' hundred'
    if lo < 10: return say_int(hi) + ' oh ' + ONES[lo]
    return say_int(hi) + ' ' + say_int(lo)

def spoken(text):
    t = text
    for a, b in SAY.items(): t = t.replace(a, b)
    t = re.sub(r"\b(\d{1,2})(st|nd|rd|th)\b", lambda m: {1: 'first', 2: 'second', 3: 'third', 11: 'eleventh', 12: 'twelfth', 13: 'thirteenth'}.get(int(m.group(1)), say_int(int(m.group(1))) + 'th'), t)
    t = re.sub(r"\b(1[0-9]{3}|20[0-9]{2})s\b", lambda m: (lambda y: y[:-1] + 'ies' if y.endswith('y') else y + 's')(say_year(int(m.group(1)))), t)
    t = re.sub(r"(?<![\d,])\b(1[0-9]{3}|20[0-9]{2})\b(?!,\d)", lambda m: say_year(int(m.group(1))), t)
    t = re.sub(r"\b\d{1,3}(,\d{3})+\b", lambda m: say_int(int(m.group(0).replace(',', ''))), t)
    t = re.sub(r"\b\d+\b", lambda m: say_int(int(m.group(0))), t)
    t = t.replace('U.S.', 'U S').replace(' BC', ' B C').replace('Mr.', 'Mister')
    t = t.replace('&', 'and')
    return t

SAY = {'Juliane': 'Yooleeahna', 'Koepcke': 'Kepkuh', 'Tarrare': 'Tarrar', 'Hinterkaifeck': 'Hinter kyfeck', 'Andreas': 'Ahndrayus', 'Juan Pujol': 'Wahn Poo-hohl', 'Dyatlov': 'Dee-aht-lov', 'Buffon': 'Boo-fohn', 'Nyos': 'Nee-ohs', 'Félicette': 'Fay-lee-set', 'Peigneur': 'Pen-yur', 'Ea-nasir': 'Ay-uh Nah-seer', 'Dagen H': 'Dah-gen H', 'Vasa': 'Vah-sah', 'Nils Olav': 'Nills Oh-lahv', 'Nils Egelien': 'Nills Eh-geh-leen', 'Autun': 'Oh-tun', 'Chassenée': 'Shah-suh-nay', 'Frau Troffea': 'Frow Troh-fay-ah', 'Fruita': 'Froo-tuh', 'Günter Schabowski': 'Goon-ter Shah-bov-skee', 'Harald Jäger': 'Harrold Yay-ger', 'Tsutomu Yamaguchi': 'Tsoo-toh-moo Yah-mah-goo-chee', 'Puteoli': 'Poo-tee-oh-lee', 'Formosus': 'For-moh-sus', 'Andarín Carvajal': 'Ahn-dah-reen Car-vah-hall', 'Taunyane': 'Tow-nyah-neh', 'Khalid': 'Hah-leed', 'Bologna': 'Boh-lohn-yah', 'Modena': 'Moh-deh-nah', 'Zanzibar': 'Zan-zih-bar', 'strychnine': 'strick-nine', 'Lustig': 'Loo-stig', 'André Poisson': 'Ahn-dray Pwah-sohn', 'Wojtek': 'Voy-tek', 'Hamadan': 'Hah-mah-dahn', 'Monte Cassino': 'Mon-tay Cass-ee-no', 'Cassino': 'Cass-ee-no', 'Lyman Cutlar': 'Lye-mun Cutler', 'Poyais': 'Poy-ayz', 'Violet Jessop': 'Violet Jess-up', 'von Osten': 'fon Oh-sten', 'Von Osten': 'Fon Oh-sten', 'Wilhelm': 'Vil-helm', 'Pfungst': 'Foongst', 'Berners': 'Burners', 'Woolpit': 'Wool-pit', 'Berthier': 'Bair-tee-ay', 'Tilsit': 'Till-sit', 'Paul Thiébault': 'Paul Tee-ay-boh', 'Tycho Brahe': 'Tye-koh Brah', 'Tycho': 'Tye-koh', 'Johannes Kepler': 'Yo-hah-nes Kepler', 'D.B. Cooper': 'D B Cooper', 'FBI': 'F B I', 'Aegean': 'Uh-jee-un',
       'Cher Ami': 'Share Ah-mee', 'Lubang': 'Loo-bahng', 'Hiroo Onoda': 'Hee-roh Oh-noh-dah', 'Onoda': 'Oh-noh-dah', 'Norio Suzuki': 'Noh-ree-oh Soo-zoo-kee', 'Bazalgette': 'Bazzle-jet', 'Thames': 'Tems',
       'Argonne': 'Ar-gon', 'Peruggia': 'Peh-roo-jah', 'Vincenzo': 'Vin-chen-zoh', 'Louvre': 'Loove', 'Scone': 'Skoon', 'Kashasha': 'Kah-shah-shah', 'Tanganyika': 'Tan-gan-yee-kah', 'Incitatus': 'In-sih-tah-tus', 'Suetonius': 'Swee-toh-nee-us',
       'Zheng Yi Sao': 'Jung Yee Sow', 'Ching Shih': 'Ching Shur', 'Zheng He': 'Jung Huh', 'Krakatoa': 'Krack-uh-toh-uh', 'Rodrigues': 'Roh-dree-gez', 'Hidesaburo Ueno': 'Hee-deh-sah-boo-roh Oo-eh-noh', 'Hachiko': 'Hah-chee-koh', 'Hachi': 'Hah-chee', 'Shibuya': 'Shih-boo-yah',
       'Seppala': 'Seh-pah-lah', 'Leonhard': 'Leonard', 'Cannae': 'Can-eye', 'Diogenes': 'Dye-oj-uh-neez', 'Othniel': 'Oth-nee-ul', 'Elasmosaurus': 'Ee-laz-muh-sore-us', 'Pepys': 'Peeps', 'Qilin': 'Chee-lin', 'qilin': 'chee-lin', 'Malindi': 'Mah-lin-dee', 'Sunol': 'Suh-nole',
       'Croatoan': 'Kroh-uh-toh-an', 'CROATOAN': 'Kroh-uh-toh-an', 'CRO ': 'C R O ', 'Pisa': 'Pee-zah', 'Tambora': 'Tam-bor-uh', 'Polidori': 'Polly-dor-ee', 'Vampyre': 'Vampire', 'Vespertilio-homo': 'Vesper-tilly-oh hoh-moh', 'Mansa Musa': 'Mahn-sah Moo-sah', 'defenestration': 'dee-fen-uh-stray-shun',
       'Ming': 'Ming', 'Iditarod': 'Eye-dit-uh-rod', 'Stanislav': 'Stan-iss-lahv', 'Sophia': 'So-fee-uh'}

@lru_cache(maxsize=16)
def _reference_hash(path, mtime, size):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def cache_key(text, speed, voice):
    if check_voice(voice) == 'shorts': return hashlib.sha256(json.dumps(['kokoro-af_heart-v1', speed, spoken(text)]).encode()).hexdigest()
    path = REFERENCES / (voice+'.wav')
    st = path.stat()
    model = [(p.name,p.stat().st_size,p.stat().st_mtime_ns) for p in sorted((MODEL_DIR/'pocket').glob('*')) if p.is_file()]
    return hashlib.sha256(json.dumps(['pocket-approved-v1',voice,speed,spoken(text),_reference_hash(str(path),st.st_mtime_ns,st.st_size),model],ensure_ascii=False).encode()).hexdigest()

def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0: return a
    s = max(0, idx[0] - int(0.02 * SR)); e = min(len(a), idx[-1] + int(0.06 * SR))
    return a[s:e]

def sentences(text):
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"\'])', text.strip())
    return [p for p in parts if p.strip()]

@lru_cache(maxsize=1)
def kokoro():
    for p in (KOKORO, KOKORO_VOICES):
        if not p.is_file(): raise FileNotFoundError(f'Missing {p}, the Shorts narrator; see tools/README.md. Do not swap in another voice.')
    from kokoro_onnx import Kokoro
    return Kokoro(str(KOKORO), str(KOKORO_VOICES))

def synth(text, speed=None, voice=None):
    voice=check_voice(voice or VOICE)
    if voice == 'shorts':
        a, _ = kokoro().create(spoken(text), voice='af_heart', speed=speed or SPEED, lang='en-us'); return trim(np.asarray(a, dtype=np.float32))
    import natural
    a,sr=natural.synth(spoken(text),voice,speed or SPEED)
    a=np.asarray(a,dtype=np.float32)
    if sr!=SR:
        from scipy.signal import resample_poly
        from math import gcd
        g=gcd(sr,SR); a=resample_poly(a,SR//g,sr//g)
    if not len(a) or not np.isfinite(a).all() or np.max(np.abs(a))<.001:
        raise RuntimeError(f'Empty or invalid synthesis for {voice}')
    return trim(a)

def narrate(rows, cache_dir, serious=False, speed=None, tight=1.0, voice=None):
    """rows: list of narration strings. Returns (audio, row_spans, words) where
    row_spans = [(start, end)] seconds and words = [(word, start, end, row)]."""
    os.makedirs(cache_dir, exist_ok=True); voice = check_voice(voice or VOICE); speed = speed or SPEED; lead = 0.25 if tight >= 1 else 0.06
    out = [np.zeros(int(lead * SR), np.float32)]
    t = lead; spans = []; words = []
    for ri, row in enumerate(rows):
        r0 = t
        for si, sent in enumerate(sentences(row)):
            # a "..." inside a sentence becomes a dramatic pause: speak the halves separately
            pieces = [p.strip() for p in re.split(r'\.\.\.|…', sent) if p.strip()]
            for pi, piece in enumerate(pieces):
                key = cache_key(piece, speed, voice)
                fn = os.path.join(cache_dir, key + '.npy')
                if os.path.exists(fn): a = np.load(fn)
                else:
                    a = synth(piece, speed, voice=voice); np.save(fn, a)
                d = len(a) / SR
                ws = piece.split()
                weights = [len(w) + 2 for w in ws]; tot = sum(weights); acc = 0
                for w, wt in zip(ws, weights):
                    ws0 = t + d * acc / tot; acc += wt; words.append((w, ws0, t + d * acc / tot, ri))
                out.append(a); t += d
                gap = 0.55 if pi < len(pieces) - 1 else (0.42 if serious else 0.30) * tight
                out.append(np.zeros(int(gap * SR), np.float32)); t += gap
        spans.append((r0, t))
        g = (0.36 if serious else 0.24) * tight
        out.append(np.zeros(int(g * SR), np.float32)); t += g
    return np.concatenate(out), spans, words
