MOOD = 'mystery'
CAST = {
    'mac': ('fox', dict(outfit='military', oc='#2f5a44', oc2='#e0b040', hat='bicorne', hc='#1c1c2a')),
    'rab': ('rabbit', dict(outfit='dress', oc='#6b5a8a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'ott': ('otter', dict(outfit='coat', oc='#5a4a3a', hat='cap', hc='#3a3a44')),
    'jud': ('owl', dict(outfit='coat', oc='#2a2026', hat='wig', hairstyle=None)),
}
ROWS = [
    dict(bg='room:7a4a4a:floor:window,curtain', chars=['mac:smug:hold:scroll'], shots='wc'),
    dict(bg='map:sea'),
    dict(bg='plain:7a5a48:5a3e34', props=[('note', 540, 1010, 1.0)], shots='pp'),
    dict(bg='sky:day:grass:jungle', shots='pp'),
    dict(bg='sky:day:sea', chars=['rab:happy:cheer', 'ott:happy:hold:gold'], props=[('ship', 540, 1100, 0.8, '#f0e6d4')], shots='wcxw'),
    dict(bg='sky:storm:sand:palms', chars=['rab:sad:down', 'ott:worried:down'], fx=['rain'], shots='wcxw'),
    dict(bg='sky:dusk:street:euro', chars=['ott:tired:hold:letter', 'rab:sad:down'], shots='wcxw'),
    dict(bg='room:6a4a3a:floor:shelf', chars=['jud:determined:down', 'mac:smug:shrug'], shots='wx'),
    dict(bg='burst:night', chars=['mac:smug:down'], shots='wc'),
]
