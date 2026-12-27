"""Episode 1: the man who sold a fake country. The full script is in comic/long/01-fake-country.md. This file draws the opening."""
MUSIC = 'sneaky'
def script(X):
    W, S, st, sc = X.W, X.S, X.study, X.scene
    def L(who, say, view=None, **k): return dict(who=who, say=say, view=view, **k)
    SEA = dict(bg='sky:day:sea', props=[('ship', 1130, 1265, 1.0, '#f0e6d4')])
    def leith(c, t, ts, u, amp, at): sc(c, t, u, SEA, ts, ch=[('rab', .16, 1340, .92, 1, 'happy', 'cheer'), ('ott', .40, 1370, .92, 1, 'happy', 'wave')]); X.label(c, 'LEITH, SCOTLAND', ts - .5, 'January 1823')
    def swap(c, t, ts, u, amp, at):
        S.sunburst(c, '#5a4a86', '#4b3d74', rot=ts * .05); c.save(); X.zoom(c, u); g = X.ease((ts - 2.9) / .6)
        S.prop(c, 'coins', 560, 1040, 1.75, ts); X.txt(c, 'REAL GOLD', 560, 1270, 110, '#ffffff', stroke=14)
        if g > 0: c.save(); c.translate(1720 + (1 - g) * 900, 900); c.rotate(.05); X.note(c, 0, 0, 1.12); c.restore(); X.txt(c, 'POYAIS MONEY', 1720 + (1 - g) * 900, 1270, 110, '#ffffff', stroke=14)
        if g > .5: X.txt(c, '>', 1085, 960, 260, '#ffcd3a', stroke=18)
        c.restore(); X.glow(c)
    CITY = dict(bg='sky:gold:street:euro'); JUN = dict(bg='sky:day:sand:jungle,palms'.replace(',', ':'))
    def city_art(c):
        X.LG.draw_bg(c, CITY, 1.); y = 1190
        for x, col in ((560, '#e9d6b0'), (1240, '#f3e6cc'), (1880, '#dcc3a0')):
            for k in range(6): X.box(c, x - 250 + k * 90, y - 300, 50, 300, 6, '#fbf3e2', 8, 0)
            X.box(c, x - 290, y - 350, 580, 60, 8, col, 9, 0); S.cel(c, X.R.P(('M', x - 300, y - 350), ('L', x, y - 480), ('L', x + 300, y - 350), ('Z',)), col, light=(8, -10), lw=9); X.box(c, x - 310, y, 620, 40, 8, col, 9, 0)
        S.cel(c, X.R.P(('M', 1060, y - 440), ('C', 1060, y - 760, 1420, y - 760, 1420, y - 440), ('Z',)), '#6fae9a', light=(20, -20), lw=10); X.box(c, 1222, y - 760, 36, 90, 6, '#e0b040', 8, 0)
    def city(c, t, ts, u, amp, at):
        c.save(); X.zoom(c, u, 1.0, 1.08); X.put(c, X.still('city', city_art)); c.restore(); X.glow(c, 'gold')
        X.flag(c, 'OPERA HOUSE', 560, 470, ts - 1.7, 560, 760); X.flag(c, 'CATHEDRAL', 1300, 330, ts - 2.5, 1240, 470); X.flag(c, '20,000 PEOPLE', 1890, 470, ts - 3.6, 1880, 760, '#8fe0a0')
    def reveal(c, t, ts, u, amp, at):   # the postcard rips away
        q = at(1); sc(c, t, u, JUN, ts); f = X.ease((q + .05) / .55)
        if f < 1:
            for sg in (-1, 1):
                c.save(); c.translate(sg * f * 1700, f * 260); c.rotate(sg * f * .18); c.move_to(W / 2, 100)
                for i in range(16): c.line_to(W / 2 + (34 if i % 2 else -34), 100 + i * 105)
                c.line_to(W / 2 + sg * 1700, 1700); c.line_to(W / 2 + sg * 1700, 100); c.close_path(); c.clip(); X.put(c, X.still('city', city_art)); c.restore()
        X.stamp(c, 'NOT REAL', W / 2, 850, 250, .5 if f == 0 and ts > 1.35 else 0)
    def jungle(c, t, ts, u, amp, at): sc(c, t, u, JUN, ts, ch=[('rab', .24, 1370, .92, 1, 'shock', 'down'), ('ott', .50, 1400, .92, 1, 'worried', 'chin'), ('mou', .76, 1390, .86, -1, 'sad', 'down')]); X.label(c, 'THE "CAPITAL CITY"', ts - .6, 'March 1823')
    def storm(c, t, ts, u, amp, at): sc(c, t, u, dict(bg='sky:storm:sand:palms', fx=['rain']), ts, ch=[('ham', .30, 1400, .9, 1, 'sad', 'down'), ('ott', .62, 1400, .92, -1, 'tired', 'down')]); X.label(c, 'ABOUT 250 PEOPLE WENT', at(0) - .3, 'At least 180 of them died')
    def cazique(c, t, ts, u, amp, at): sc(c, t, u, dict(bg='room:6a3a4a:floor:window,curtain'), ts, soft=1, b=1.1, ch=[('caz', .47, 1390, 1.28, 1, 'smug', 'hold', 'scroll')])
    def title(c, t, ts, u, amp, at):
        S.sunburst(c, '#ffd75e', '#f6bc3c', rot=ts * .12); X.glow(c); X.who(c, 'her', W * .12, 1500, 1.0, 1, t, 'smug'); X.who(c, 'him', W * .88, 1500, 1.0, -1, t, 'happy')
        X.txt(c, 'THE MAN WHO SOLD A', W / 2, 720, 190, '#ffffff', stroke=24); c.save(); c.translate(W / 2, 1010); c.scale(*[max(.01, X.pop(ts - .35, .3))] * 2); X.txt(c, 'FAKE COUNTRY', 0, 0, 330, '#ff5a4a', stroke=30, rot=-.02); c.restore()
    def P1(c, t, ts, u, amp, at): X.part_card(c, 'PART ONE', 'The Soldier', ts)
    mp = X.Map(-4.2, 56.4, 11, [('Loch Katrine', -4.5, 56.27, 1), ('Edinburgh', -3.19, 55.95, 0), ('Glasgow', -4.25, 55.86, 0)])
    def born(c, t, ts, u, amp, at): mp(c, ts); X.label(c, 'GREGOR MACGREGOR', ts - .8, 'Born December 24, 1786')
    def fam(c, tb):
        X.paper(c); X.portrait(c, 'rob', 1090, 440, 420, 500, tb + 3, 'determined'); X.portrait(c, 'boy', 1690, 440, 420, 500, tb, 'happy', f=-1)
        X.txt(c, 'ROB ROY', 1300, 1070, 100); X.txt(c, 'famous outlaw', 1300, 1140, 54, font='Comic Relief'); X.txt(c, 'GREGOR', 1900, 1070, 100); X.txt(c, 'great-great-nephew', 1900, 1140, 46, font='Comic Relief')
    def family(c, t, ts, u, amp, at): st(c, t, u, amp, 'her', fam, {'her': 'neutral'}, tb=ts)
    def crime(c, t, ts, u, amp, at): st(c, t, u, amp, 'two', ex={'him': 'smug', 'her': 'neutral'})
    def army(c, t, ts, u, amp, at): sc(c, t, u, dict(bg='sky:day:grass:hills:mountains'), ts, soft=1, ch=[('mac', .47, 1390, 1.2, 1, 'smug', 'fist')]); X.label(c, 'BRITISH ARMY, 1803', ts - .4, 'Age 16')
    def jobs(c, tb):
        X.paper(c); X.txt(c, 'ARMY JOBS FOR SALE', 1600, 500, 130); c.rectangle(1090, 545, 1020, 9); c.set_source_rgb(*X.D.hexc(X.INK)); c.fill()
        for i, (n, p, d) in enumerate((('ENSIGN', '£450', .8), ('CAPTAIN', '£900', 99))):
            y = 740 + i * 250; X.txt(c, n, 1100, y, 150, align='left'); X.txt(c, p, 2110, y, 150, '#2f7a4a', align='right')
        X.txt(c, 'no experience needed', 1600, 1180, 66, '#8a5a3c', font='Comic Relief')
    def buy(c, t, ts, u, amp, at): st(c, t, u, amp, 'him', jobs, {'him': 'worried'}, tb=ts)
    def wed(c, t, ts, u, amp, at): sc(c, t, u, dict(bg='room:8a9ab8:floor:window,curtain'), ts, soft=1, ch=[('mac', .29, 1370, 1.05, 1, 'happy', 'down'), ('maria', .71, 1370, 1.0, -1, 'happy', 'down')]); X.label(c, 'JUNE 1805', ts - .4, 'He marries Maria Bowater')
    def alone(c, t, ts, u, amp, at): sc(c, t, u, dict(bg='room:4a5068:floor:window,curtain'), ts, soft=1, b=1.1, ch=[('sir', .47, 1390, 1.2, 1, 'sad', 'down')]); X.label(c, 'DECEMBER 1811', ts - .3)
    def cardb(c, tb):
        X.paper(c, 1010, 520, 1180, 600, '#fffaf0'); X.txt(c, 'SIR GREGOR MACGREGOR', 1600, 780, 122); X.txt(c, 'BARONET', 1600, 920, 100, '#8a5a3c'); X.txt(c, 'very important, definitely real', 1600, 1040, 58, '#8a5a3c', font='Comic Relief')
    def sirv(c, t, ts, u, amp, at): st(c, t, u, amp, 'her', cardb, {'her': 'smug'}, tb=ts); X.stamp(c, 'NOPE', 1600, 900, 300, at(2))
    def practice(c, t, ts, u, amp, at): st(c, t, u, amp, 'two', ex={'him': 'smug', 'her': 'neutral'}, pose={'him': 'shrug'})
    two = lambda ex, pose=None: (lambda c, t, ts, u, amp, at: st(c, t, u, amp, 'two', ex=ex, pose=pose))
    return [
        L('her', "In January of 1823, almost two hundred people climbed onto a ship in Scotland. They were moving to a brand new country.", leith),
        L('her', "Some of them had already bought land there. Some even traded in their gold, for the local money.", swap),
        L('her', "The capital city had an opera house, a cathedral, and about twenty thousand people.", city, pause=.35),
        L('him', "Ooh, sounds nice. What's it called?", two({'him': 'neutral', 'her': 'neutral'})),
        L('her', "Poyais.", pause=.35), L('him', "Huh. Never heard of it.", pause=.45),
        L('her', "That's because it didn't exist.", reveal, hush=2.4, pause=.5),
        L(None, '', len=1.5, snd=[(.0, 'boom', .8)]),
        L('her', "There was no city. No opera house. No bank. They spent two months crossing the ocean. And when they got off the ship, it was just jungle.", jungle, pause=.4),
        L('her', "At least a hundred and eighty people died because of this fake country.", storm, pause=.5),
        L('her', "And the man who made it all up? He was never found guilty.", cazique, pause=.3),
        L('him', "Wait. What?", two({'him': 'shock', 'her': 'neutral'}), pause=.3),
        L('her', "Yeah. So today, we're going to figure out how one guy invented an entire country, and got people to move there."),
        L(None, '', title, len=3.4, theme=1, snd=[(.35, 'boom', .7)]),
        L(None, '', P1, len=2.2, snd=[(.1, 'boom', .5)]),
        L('her', "His name was Gregor MacGregor. He was born in Scotland, on Christmas Eve, 1786.", born),
        L('her', "And if you've ever heard of Rob Roy, the famous Scottish outlaw? That was his great great uncle.", family),
        L('him', "So crime kind of runs in the family.", crime, pause=.35),
        L('her', "When he was sixteen, he joined the British Army as an officer. But he didn't earn it. Back then, if your family had money, you could just buy the job.", army),
        L('him', "Hold on. You could buy being in charge of people with guns?", buy),
        L('her', "Yep. His cost around four hundred and fifty pounds."),
        L('her', "Two years later, he married an admiral's daughter named Maria, and she was rich. Two months after the wedding, he bought himself a promotion to captain.", wed, pause=.35),
        L('her', "But in 1811, Maria died. And her family's money was gone too.", alone, pause=.45),
        L('her', "By then, he'd started introducing himself as Sir Gregor MacGregor, baronet.", sirv),
        L('him', "Was he a Sir?"), L('her', "Nope.", pause=.4),
        L('him', "Okay. So he made up a title first, and then he worked his way up to a whole country.", practice, pause=.3),
        L('her', "Pretty much. But first, he had to become a war hero. And that part is actually true.", pause=.6),
    ]
