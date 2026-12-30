"""Scene picks and hand-made scenes for newopen.py. A string picks from the video's old opening: '1' = only the second scene, '10' = second one first."""
from gags9 import *
C = lambda bg, *t, **k: Sc(0, bg, *t, mood='night', **k)
OV = {
 '15': lambda L: (Sc(0, 'room:c9b8a0:floor:columns', p('painting', .62, 700, 1.7, None, (.55, D(x=.5, y=1180, d=.3)), z=1), a('peru', .40, 1240, 1.1, 1, 'grin', 'point', None, (.55, D(ex='laugh', pose='cheer'))), shake=.6), Sc(1, 'room:c9b8a0:floor:columns', a('peru', -.2, 1300, 1.05, 1, 'smug', 'hold', 'painting', (.02, D(x=1.2, d=1.8)), hop=3.4, amp=50), a('guard', .22, 1230, .95, 1, 'shock', 'cheer', z=0), scroll=0, shake=.1)),
 '287': lambda L: (C('room:3a2a44:floor:stone', p('dummy', .48, 1480, .98, 'arm'), cam=(1.0, 1.12), shake=[.03]), C('room:3a2a44:floor:stone', a('crew', .30, 1260, 1.05, 1, 'shock', 'cover'), p('dummy', .80, 1360, .7, 'arm', z=0), shake=[.05])),
 '288': lambda L: (C('room:4a4048:floor:stone', p('hatch', .5, 1180, 1.7, 'eyes'), cam=(1.0, 1.25)),),
 '289': lambda L: (C('room:3a3840:floor:stone', p('coffins', .5, 1390, 1.0, None), cam=(1.0, 1.15), shake=[.03]), C('room:3a3840:floor:stone', a('b1', .32, 1290, 1.0, 1, 'shock', 'cover'), p('coffins', .78, 1290, .55, None, z=0), shake=.05)),
 '290': lambda L: (C('sky:night:grass:trees:moon', p('bellgrave', .48, 1390, 1.25, None), cam=(1.0, 1.15), shake=[.03, 1.0]), C('sky:night:grass:trees:moon', a('kee', .3, 1270, 1.0, 1, 'shock', 'cover'), p('bellgrave', .76, 1370, .8, None, z=0), shake=.05)),
}
OV.update({k: '10' for k in '06 12 13 20 21 22 26 34 36 38 40 42 47 53 54 55 56 166 189 190 191 195 197 201 203 205 212 214'.split()}); OV['209'] = '12'
OFF = {}; DOWN = {'195': -.4, '10': -.3}
OV.update({k: '10' for k in '224 232 240 248 249 252 256 257 259 260 269'.split()}); OV['209'] = '01'; OV['230'] = '0'; OFF['13'] = .7
OV['221'] = lambda L: (Sc(0, 'sky:day:clouds', p('lawnchair', .5, 1560, 1.15, None, (0, D(y=1330, d=2.2)), z=1), shake=[.03]), Sc(1, 'burst:blue', a('pil', .5, 1250, 1.12, 1, 'shock', 'cheer'), shake=[.05]))
OFF['232'] = 1.2
OFF.pop('232', None); OV['232'] = lambda L: (Sc(0, 'burst:red', p('nickel', .5, 1130, 1.35, {'open': 1, 'at': .45}), shake=[.5]), Sc(1, 'sky:day:street:euro', p('nickel', .5, 1180, 1.15, {'open': 1, 'at': -1}), shake=[.03]))
OV['291'] = lambda L: (Sc(0, 'burst:red', a('s1', .17, 1230, .8, 1, 'smug', 'wave', z=0), a('s2', .84, 1230, .8, -1, 'grin', 'wave', z=0), a('ju', .5, 1290, 1.05, 1, 'grin', 'cheer'), shake=[.05]), Sc(1, 'room:c9b8a0:floor:columns', a('ge', .27, 1270, 1.05, 1, 'happy', 'point'), a('ju', .76, 1270, 1.0, -1, 'smug', 'whisper'), shake=[.03]))
