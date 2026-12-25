STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 126
JINGLE = [(5, .30)]
A = dict(coat='#e4e8f6', coatdk='#4a4a90', scarf='space')
CAST = {
    'wal': ('fox', dict(A, trim='#e0503c')), 'tom': ('husky', dict(A, trim='#3a78d8')),
    'owl': ('cat', dict(coat='#f0ecf8', coatdk='#6a5aa0', trim='#c83a5a', scarf='suit', hat='headset')), 'dog': ('bear', dict(coat='#4a6a9c', coatdk='#1c2458', trim='#f0a030', scarf='suit', hat='headset')),
    'guide': ('retriever', dict(coat='#3f7a6a', coatdk='#14304a', trim='#f0b43c', scarf='suit')), 'santa': ('fox', dict(A, trim='#e0503c', hat='santa')),
}
ROWS = [
    dict(bg='orbit', chars=['tom:shock:point', 'wal:shock:down'], back=['sleightop'], shots='wcx'),
    dict(bg='orbit', back=['capsules'], shots='pp'),
    dict(bg='cabin', chars=['tom:determined:hold:mic', 'wal:grin:down'], shots='wcxc'),
    dict(bg='control', chars=['owl:worried:hold:phone', 'dog:shock:cheer'], fx=['motes'], shots='wcx'),
    dict(bg='orbit', back=['sleighbig'], fx=['motes'], shots='pp'),
    dict(bg='cabin', chars=['wal:happy:hold:harmonica', 'tom:laugh:hold:bells'], back=['notes'], shots='wcxw'),
    dict(bg='control', chars=['owl:laugh:hold:phone', 'dog:laugh:cheer'], bubble_char='owl', fx=['motes'], shots='wcx'),
    dict(bg='museum', chars=['guide:happy:point'], fx=['motes'], shots='wcw'),
    dict(bg='gold', chars=['santa:laugh:hold:harmonica'], back=['notes'], shots='wcw', lower=150),
]
