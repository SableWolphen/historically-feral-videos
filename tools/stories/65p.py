STYLE = 'painted'
MOOD = 'playful'
CAST = {
    'och': ('walrus', dict(coat='#4a4a7c', coatdk='#141232', trim='#c8323c', scarf='suit', hat='tophat')), 'cat': ('cat', dict(coat='#a83a6c', coatdk='#3c0c3c', trim='#f0c040')),
    'fox': ('fox', dict(coat='#3a6a94', coatdk='#121c48', trim='#f0b43c', hat='tophat')), 'cop': ('bear', dict(coat='#34508c', coatdk='#10184a', trim='#f0b43c', scarf=False, hat='officer')),
    'sea': ('seal', dict(coat='#2f4680', coatdk='#0e1440', trim='#f0d8a0', scarf=False, hat='officer')), 'eng': ('squirrel', dict(coat='#b07a4c', coatdk='#4a2040', trim='#3a8a8c')),
}
ROWS = [
    dict(bg='nyc', chars=['cat:happy:cheer', 'fox:laugh:cheer'], back=['ball'], fx=['motes'], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='nyc', chars=['och:laugh:cheer'], back=['fireworks'], shots='wcwc'),
    dict(bg='nyc', chars=['cop:angry:point', 'cat:shock:down'], back=['fireworks'], fx=['embers'], shots='wxcw'),
    dict(bg='harbor', chars=['sea:determined:hold:spyglass'], fx=['motes'], shots='wcwc'),
    dict(bg='study', chars=['eng:happy:point', 'och:smug:hold:blueprint'], back=['ball'], fx=['motes'], shots='wcxw'),
    dict(bg='nyc', chars=['fox:laugh:cheer', 'cat:laugh:cheer'], back=['balldrop', 'fireworks'], shots='pcx'),
    dict(bg='nycdark', chars=['fox:sad:down', 'cat:sad:down'], shots='wcxw'),
    dict(bg='gold', chars=['och:happy:hold:wine'], fx=['motes'], shots='wcw', lower=150),
]
