MOOD = 'playful'
CAST = {
    'abe': ('bear', dict(outfit='tunic', oc='#8a6a4a', oc2='#5a4030', fur='#2b2730', light='#6a6070', hair='#1c1518', hairstyle='messy')),
    'abe2': ('bear', dict(outfit='suit', oc='#1c1518', hat='tophat', fur='#2b2730', light='#6a6070', hair='#1c1518', acc=('beard',))),
    'jack': ('boar', dict(outfit='tunic', oc='#a83a2a', oc2='#5a4030')),
    'crowd': ('raccoon', dict(outfit='tunic', oc='#6b5a3a', hat='fieldhat')),
    'hank': ('wolf', dict(outfit='military', oc='#5a6a4a', hat='cap', hc='#5a6a4a')),
}
ROWS = [
    dict(bg='sky:day:sand:hills', chars=['abe:determined:cheer', 'jack:shock:cheer'], shots='wcx'),
    dict(bg='map:continent', labels=[('Illinois', 540, 900), ('New Salem', 520, 1150)], pin=(520, 1060)),
    dict(bg='room:a8865a:floor:shelf', chars=['abe:happy:down', 'crowd:smug:point']),
    dict(bg='sky:day:sand:hills', chars=['jack:angry:fist', 'abe:determined:fist', 'crowd:shock:cheer']),
    dict(bg='room:a8865a:floor:window', chars=['abe:smug:down'], props=[('scroll', 800, 900, 1.0)]),
    dict(bg='sky:day:grass:hills', chars=['hank:grin:cheer', 'abe:shock:down']),
    dict(bg='room:e8dcc8:floor:window,curtain', chars=['abe2:smile:down'], shots='wc'),
    dict(bg='burst:gold', chars=['abe2:smug:down']),
    dict(bg='sky:day:sand:hills', chars=['abe2:grin:fist'], shots='wc'),
]
