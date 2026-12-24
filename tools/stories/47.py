MOOD = 'warm'
CAST = {
    'woj': ('bear', dict(outfit='uniform', oc='#7a7a4a', hat='cap', hc='#6a6a3e')),
    'cub': ('bear', dict(outfit='none', fur='#9a6844')),
    'wolf': ('wolf', dict(outfit='uniform', oc='#7a7a4a', hat='brodie', hc='#5a5e3a')),
    'dog': ('dog', dict(outfit='uniform', oc='#7a7a4a', hat='cap', hc='#6a6a3e')),
    'off': ('fox', dict(outfit='uniform', oc='#6a6a44', hat='police', hc='#5a5a38', acc=('mustache',))),
}
ROWS = [
    dict(bg='sky:day:sand:hills', chars=['woj:happy:wave'], shots='wc'),
    dict(bg='map:asia'),
    dict(bg='sky:sunset:sand:hills', chars=['cub:happy:cheer', 'wolf:laugh:down', 'dog:happy:wave'], props=[('mooring', 540, 1250, 1.0)], shots='wcwx'),
    dict(bg='sky:day:sand:hills', chars=['woj:grin:hold:glass', 'dog:laugh:down'], props=[('barrel', 540, 1330, 0.9)], shots='wc'),
    dict(bg='sky:day:sea', chars=['off:determined:hold:paper', 'woj:smile:down'], props=[('ship', 540, 1080, 0.7, 'steam')], shots='wxw'),
    dict(bg='map:europe'),
    dict(bg='burst:gold', props=[('badge', 540, 1180, 1.0)], shots='pp'),
    dict(bg='sky:day:grass:hills', chars=['woj:happy:down', 'wolf:happy:wave'], shots='wc'),
    dict(bg='burst:gold', chars=['woj:happy:wave'], shots='wc'),
]
