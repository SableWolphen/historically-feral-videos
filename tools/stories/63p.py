STYLE = 'painted'
MOOD = 'adventure'
B = dict(coat='#8a6a54', coatdk='#36203c', trim='#b8483c')
CAST = {
    'geo': ('retriever', dict(coat='#3a5aa8', coatdk='#141a50', trim='#f0dca8', scarf=False, hat='tricorn')),
    'rac': ('raccoon', dict(B, hat='tricorn')), 'bea': ('bear', dict(B, coat='#6a7a5c', coatdk='#20303c', trim='#d0a040')),
    'rall': ('boar', dict(coat='#34487c', coatdk='#10163c', trim='#d03a44', scarf=False)),
}
ROWS = [
    dict(bg='river', chars=['geo:determined:point', 'rac:worried:down'], back=['floes'], fx=['boatfront', 'snow'], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='woods', chars=['rac:tired:down', 'bea:sad:down', 'geo:worried:down'], fx=['snow'], shots='wcxw'),
    dict(bg='hearth', chars=['rall:smug:hold:mug'], fx=['embers'], shots='wcwc'),
    dict(bg='river', back=['floes', 'boats'], fx=['snow'], shots='ppp'),
    dict(bg='woods', chars=['geo:determined:point', 'bea:tired:down', 'rac:worried:down'], fx=['snow'], shots='wcx'),
    dict(bg='snowtown', chars=['geo:angry:hold:saber', 'rall:shock:cheer'], back=['smoke'], fx=['snow'], shots='wcxw'),
    dict(bg='study', chars=['rall:angry:shrug'], fx=['motes'], shots='wcwc'),
    dict(bg='dawn2', chars=['geo:happy:hold:saber'], fx=['snow'], shots='wcw', lower=100),
]
