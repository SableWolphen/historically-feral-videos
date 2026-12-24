MOOD = 'playful'
CAST = {
    'cut': ('coyote', dict(outfit='buckskin', oc='#a8865a', hat='fieldhat', hc='#6b4a33')),
    'brit': ('bulldog', dict(outfit='military', oc='#b8323a', oc2='#f4f1ea', hat='tophat', acc=('mustache',))),
    'us': ('wolf', dict(outfit='military', oc='#2a3a6a', oc2='#e0b040', hat='cap', hc='#2a3a6a')),
    'adm': ('walrus', dict(outfit='military', oc='#1f2a44', oc2='#e0b040', hat='bicorne', hc='#1c1c2a')),
    'kai': ('boar', dict(outfit='military', oc='#3a4a6a', oc2='#e0b040', acc=('mustache',), hat='crown')),
}
PIG = lambda x, y, s, f=False: ('pig', x, y, s, '#e8a0a0', dict(flip=f))
ROWS = [
    dict(bg='sky:day:grass:hills:trees', quads=[PIG(540, 1230, 1.35)], shots='pp'),
    dict(bg='map:coast'),
    dict(bg='sky:day:grass:hills:pines', chars=['cut:angry:fist'], quads=[PIG(740, 1290, 1.0, True)], shots='pwcw'),
    dict(bg='sky:day:grass:hills', chars=['brit:angry:point', 'cut:angry:fist'], shots='wcxt'),
    dict(bg='sky:day:sea:hills', props=[('ship', 300, 1130, .75, '#f0e6d4'), ('ship', 790, 1210, .95, '#f0e6d4')], shots='pp'),
    dict(bg='sky:sunset:sea', chars=['adm:tired:cover'], props=[('ship', 800, 1100, .6, '#f0e6d4')], bubble_char='adm', shots='wc'),
    dict(bg='sky:day:grass:hills:pines', chars=['us:happy:wave', 'brit:happy:wave'], props=[('mooring', 540, 1240, 1.0)], shots='wcx'),
    dict(bg='room:8a5a4a:floor:window,curtain', chars=['kai:determined:hold:scroll'], shots='wc'),
    dict(bg='burst:gold', quads=[PIG(530, 1240, 1.3)], shots='p'),
]
