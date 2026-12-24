MOOD = 'serious'
CAST = {
    'mou': ('mouse', dict(outfit='dress', oc='#6a5a7a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'bea': ('beaver', dict(outfit='apron', oc='#5a6a7a', hat='cap', hc='#3a3a44')),
    'dog': ('dog', dict(outfit='coat', oc='#4a4a3a', hat='cap', hc='#3a3a34')),
    'man': ('fox', dict(outfit='suit', oc='#3a3a4a', oc2='#8a2a34', hairstyle='slick')),
    'jud': ('owl', dict(outfit='coat', oc='#2a2430', glasses=True, hairstyle=None)),
    'eng': ('hare', dict(outfit='suit', oc='#4a6a7a', glasses=True, hat='hardhat')),
}
M = '#4a2418'
ROWS = [
    dict(bg='sky:day:street:modern', props=[('wave', 540, 1350, 1.4, M)], shots='pp'),
    dict(bg='map:coast'),
    dict(bg='sky:day:street:modern', props=[('steeltank', 540, 1290, 1.15)], shots='pp'),
    dict(bg='sky:day:street:modern', chars=['bea:worried:point', 'man:smug:shrug'], props=[('steeltank', 540, 1230, 1.0, 'leak')], shots='wpcx'),
    dict(bg='sky:day:street:modern', props=[('steeltank', 330, 1130, .95, 'leak'), ('wave', 640, 1520, 1.25, M)], shots='pp'),
    dict(bg='sky:dusk:street:modern', chars=['dog:sad:down', 'mou:sad:down'], shots='wcx'),
    dict(bg='room:6a5a4a:floor:shelf', chars=['jud:determined:down', 'man:worried:down'], shots='wcx'),
    dict(bg='room:9aa4a8:floor:window', chars=['eng:determined:hold:blueprint'], shots='wcw'),
    dict(bg='sky:sunset:street:modern', chars=['bea:neutral:down', 'mou:smile:down'], shots='wc'),
]
