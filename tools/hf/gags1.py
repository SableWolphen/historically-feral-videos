from opens import gag, A, Pr, Sc
P = dict
# ---- the first week
gag('09',
    Sc(0, 'sky:day:grass:euro:trees', A('conroy', (0, P(x=.70, y=1290, s=.98, f=-1, ex='angry', pose='down')), (.75, P(ex='shock')), (1.35, P(ex='worried', pose='fist'))),
       A('stubby', (0, P(x=.10, y=1560, s=.62, ex='happy')), (.12, P(x=.26, y=1480, d=.5)), (1.3, P(y=1400, ex='determined', s=.70, d=.18)), hop=0), txt=[('ATTENTION!', .72, .5, 380, 180, '#ffcd3a')], shake=.72, cam=(1, 1.06)),
    Sc(1.95, 'burst:gold', A('stubby', (0, P(x=.47, y=1500, s=1.12, ex='smug', pose='down')), (.12, P(y=1240, s=1.24, ex='smug', pose='cheer')), (.9, P(pose='chin'))), A('conroy', (0, P(x=.92, y=1650, s=.66, f=-1, ex='shock', pose='cover')), (.3, P(y=1270)), z=0), txt=[('SERGEANT!', .25, .5, 380, 190, '#8fe0a0')], cam=(1.12, 1.0)),
    line='This stray dog outranked actual soldiers. And he earned it.', snd=[(0, 'whoosh'), (.72, 'boom'), (1.3, 'boing'), (1.95, 'whoosh'), (2.2, 'pop')])
gag('59',
    Sc(0, 'snowtown', A('ham', (0, P(x=.34, y=1270, s=1.0, ex='happy', pose='hold', hold='gift')), (1.15, P(ex='shock', f=1)), (1.7, P(x=.24, ex='worried'))), A('pur', (0, P(x=1.45, y=1230, s=1.05, f=-1, ex='angry', pose='point')), (1.05, P(x=.80, d=.16))), fx=['snow'], txt=[('BUSTED!', 1.12, .5, 360, 240, '#ff6a5a')], shake=1.12, cam=(1.0, 1.05)),
    Sc(2.35, 'snowtown', A('pur', (0, P(x=.60, y=1290, s=1.18, f=-1, ex='smug', pose='hold', hold='gift'))), A('ham', (0, P(x=.10, y=1500, s=.74, ex='sad')), (.2, P(y=1330)), z=0), fx=['snow'], txt=[('MINE NOW', .3, .52, 360, 190, '#ffcd3a')], cam=(1.1, 1.0)),
    line='This town made Christmas illegal. Celebrate it, and you got fined.', snd=[(0, 'pop'), (1.05, 'whoosh'), (1.14, 'boom'), (2.35, 'yoink')])
gag('58',
    Sc(0, 'hearth', A('rac', (0, P(x=.27, y=1240, s=.9, ex='laugh', pose='cheer')), (1.2, P(x=.33, ex='shock', pose='hold', hold='mug'))), A('fox', (0, P(x=.76, y=1240, s=.9, f=-1, ex='happy', pose='hold', hold='mug')), (.9, P(ex='angry', pose='fist', hold=None)), (1.5, P(ex='laugh', pose='cheer'))),
       Pr('held', (0, P(x=.72, y=1100, s=1.2, a=0., opt='mug', d=.05)), (.95, P(a=1., d=.02)), (.98, P(x=.45, y=620, rot=-4., d=.35)), (1.33, P(x=.40, y=2100, rot=-7., d=.4)), z=2), fx=['embers'], txt=[('SMASH!', 1.35, .5, 350, 250, '#ff8f78')], shake=1.35),
    Sc(2.2, 'broken', A('rac', (0, P(x=.25, y=1290, s=.88, ex='laugh', pose='cheer')), hop=3.2, amp=90, wob=.07), A('fox', (0, P(x=.77, y=1290, s=.88, f=-1, ex='laugh', pose='cheer')), hop=2.7, amp=100, wob=-.08), A('squ', (0, P(x=.5, y=1500, s=.8, ex='angry', pose='fist')), hop=3.7, amp=80, wob=.06, z=2), fx=['glass'], txt=[('RIOT!', .1, .5, 330, 290, '#ffcd3a')], shake=[0, .7]),
    line='Army cadets started a riot. Over eggnog.', end=3.9, snd=[(0, 'pop'), (.98, 'whoosh'), (1.35, 'crash'), (2.2, 'boom'), (2.9, 'crash')])
gag('167',
    Sc(0, 'street', A('bil', (0, P(x=.34, y=1240, s=1.05, ex='happy', pose='hold', hold='candy')), (.9, P(ex='smug'))), A('kid', (0, P(x=1.3, y=1400, s=.75, f=-1, ex='happy', pose='cheer')), (.35, P(x=.80, d=.3)), (1.25, P(ex='happy', pose='hold', hold='candy')), hop=0), txt=[('YUM!', 1.25, .68, 420, 230, '#ffcd3a')], cam=(1, 1.06)),
    Sc(2.1, 'street', A('kid', (0, P(x=.5, y=1330, s=1.25, ex='happy', pose='hold', hold='candy')), (.45, P(ex='gag', pose='down', hold=None)), wob=.012), A('bil', (0, P(x=.92, y=1290, s=.72, f=-1, ex='happy')), (.6, P(ex='shock', pose='cover')), z=0), txt=[('UH OH...', .5, .5, 380, 220, '#9ae06a')], cam=(1.0, 1.12), shake=.45, soft=6),
    line="This guy sold poison candy to a whole town. And he had no idea.", snd=[(.35, 'whoosh'), (1.25, 'pop'), (2.55, 'down')])
gag('08',
    Sc(0, 'room:a8a0b0:floor:window,columns', A('bull', (0, P(x=.22, y=1260, s=1.0, ex='angry', pose='down')), (.55, P(x=.36, ex='angry', pose='point', d=.12)), (1.0, P(ex='smug'))), A('cat1', (0, P(x=.74, y=1260, s=.95, f=-1, ex='worried', pose='shrug')), (.62, P(x=1.7, y=700, rot=2.6, ex='shock', pose='cheer', d=.42))), txt=[('SHOVE!', .6, .58, 360, 250, '#ff8f78')], shake=.6),
    Sc(1.45, 'speed:8bc8e4', A('cat1', (0, P(x=.30, y=250, s=.72, ex='shock', pose='cheer', rot=-.3)), (.02, P(x=.26, y=1330, rot=.35, d=2.4)), wob=.10), A('cat2', (0, P(x=.72, y=-150, s=.72, f=-1, ex='shock', pose='cheer', rot=.3)), (.02, P(x=.76, y=1080, rot=-.4, d=2.4)), wob=-.12), A('cat3', (0, P(x=.5, y=-700, s=.72, ex='shock', pose='cheer', rot=2.9)), (.02, P(x=.5, y=720, rot=3.4, d=2.4)), wob=.09, z=0), txt=[('AAAAH!', .2, .5, 1560, 230, '#ffcd3a')], cam=(1.0, 1.1)),
    snd=[(.6, 'slap'), (.68, 'whoosh'), (1.45, 'down')])
