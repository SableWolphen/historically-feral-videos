MOOD = 'playful'
CAST = {
    'maj': ('bulldog', dict(outfit='uniform', oc='#7a7a4a', hat='fieldhat', hc='#8a7a4a', acc=('mustache',))),
    'hare': ('hare', dict(outfit='uniform', oc='#7a7a4a', hat='fieldhat', hc='#8a7a4a')),
    'dog': ('dog', dict(outfit='uniform', oc='#7a7a4a', hat='brodie', hc='#5a5e3a')),
    'farm': ('sheep', dict(outfit='tunic', oc='#7a5a3a', hat='cap', hc='#5a4a3a')),
}
E = lambda x, y, s, f=0, ph=0, ex='neutral', g=0: ('emu', x, y, s, dict(gait=g, ph=ph, ex=ex), bool(f))
ROWS = [
    dict(bg='sky:day:sand:hills', chars=['maj:shock:cheer'], props=[E(860, 1330, .8, 1, .4, 'neutral', 9)], shots='wc'),
    dict(bg='map:australia'),
    dict(bg='sky:day:sand:hills', chars=['farm:sad:point', 'maj:determined:fist'], props=[('wheat', 540, 1600, .95, None, True)], shots='wcxw'),
    dict(bg='sky:day:sand:hills', props=[E(250, 1130, .62, 0, .7, 'neutral', 10), E(620, 1270, .8, 0, 0, 'neutral', 10), E(900, 1060, .5, 0, .3, 'neutral', 11), ('wheat', 540, 1660, .95, None, True)], shots='pp'),
    dict(bg='sky:sunset:sand:hills', chars=['hare:shock:cover', 'maj:shock:down'], props=[('lewisgun', 540, 1500, 1.0, None, True)], shots='wcxw'),
    dict(bg='sky:day:sand:hills', chars=['dog:shock:cheer'], props=[('car', 480, 1640, 2.0, '#6a6a4a', True), E(930, 1150, .55, 0, 0, 'neutral', 11)], shots='wcw'),
    dict(bg='sky:dusk:sand:hills', chars=['maj:tired:shrug', 'dog:sad:down'], bubble_char='maj', shots='wcw'),
    dict(bg='room:8a7a5a:floor:window', chars=['maj:smug:hold:paper'], shots='wcw'),
    dict(bg='burst:gold', props=[E(330, 1180, .95, 0, 0, 'shout'), E(800, 1240, .8, 0, .8, 'neutral')], shots='pp'),
]
