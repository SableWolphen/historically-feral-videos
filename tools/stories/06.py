MOOD = 'playful'
CAST = {
    'baz':  ('beaver', dict(outfit='coat', oc='#3b3f5c', oc2='#8a2a2a', hat='tophat', acc=('mustache',), hairstyle='slick')),
    'mp':   ('badger', dict(outfit='suit', oc='#2a2638', oc2='#c62828', hat='tophat', hairstyle='slick')),
    'mp2':  ('badger', dict(outfit='suit', oc='#3a3448', oc2='#2f6e49', hairstyle='curly', fur='#8a8892', glasses=True)),
    'maid': ('mouse',  dict(outfit='apron', oc='#6b5a8a', hat='bonnet', hc='#ffffff', hairstyle='bun')),
}
ROWS = [
    dict(bg='room:8a6a4a:floor:window,curtain', chars=['mp:gag:cover', 'mp2:gag:cover'], fx=['stink'], animate=True),
    dict(bg='map:coast', labels=[('London', 300, 760), ('River Thames', 560, 1120)], pin=(470, 900)),
    dict(bg='sky:day:sea:euro:sun', chars=['mp:tired:down'], fx=['stink'], animate=True, shots='pwc'),
    dict(bg='room:8a6a4a:floor:window,curtain', chars=['maid:worried:hold', 'mp:gag:cover']),
    dict(bg='room:7a5a44:floor:shelf', chars=['mp:shock:point', 'mp2:worried:shrug']),
    dict(bg='room:5a6a7a:floor:window', chars=['baz:determined:hold:blueprint', 'mp:happy:cheer']),
    dict(bg='room:8a6a5a:mud:stone', chars=['baz:smug:point', 'maid:happy:down'], mood='night'),
    dict(bg='burst:gold', chars=['baz:grin:cheer'], shots='wc'),
    dict(bg='sky:day:sea:euro:sun', chars=['mp:happy:wave']),
]
