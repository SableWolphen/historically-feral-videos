MOOD = 'playful'
CAST = {
    'ty': ('lynx', dict(outfit='coat', oc='#3a3050', oc2='#f4f1ea', metalnose=True, fur='#d88a4a', hair='#a8502a', acc=('mustache',), mustc='#a8502a')),
    'young': ('lynx', dict(outfit='coat', oc='#7a2a34', oc2='#f4f1ea', fur='#d88a4a', hair='#a8502a')),
    'sci': ('owl', dict(outfit='coat', oc='#e8e8ec', glasses=True, hairstyle=None)),
    'king': ('bear', dict(outfit='robe', oc='#8a2a3a', oc2='#e0b040', hat='crown')),
    'guest': ('greyhound', dict(outfit='coat', oc='#4a3a5a', oc2='#f4f1ea')),
    'kep': ('mouse', dict(outfit='coat', oc='#2a3a4a', oc2='#f4f1ea', acc=('beard',))),
}
MO = lambda x, y, s, f=False: ('moose', x, y, s, '#6b4a33', dict(flip=f))
ROWS = [
    dict(bg='sky:night:street:euro', chars=['ty:determined:hold:sword'], shots='wc'),
    dict(bg='map:europe'),
    dict(bg='room:6a4a4a:floor:shelf', chars=['ty:smug:point'], fx=[], props=[('sparkles', 640, 760, .7, None, True)], shots='wc'),
    dict(bg='room:a8b8c0:floor:window', chars=['sci:shock:hold:bone'], shots='wcw'),
    dict(bg='sky:night:sea:noclouds', chars=['ty:happy:point', 'king:happy:down'], props=[('bigstar', 560, 460, 1.0)], shots='wcxw'),
    dict(bg='room:7a5a4a:floor:fireplace', quads=[MO(500, 1260, 1.0)], shots='p'),
    dict(bg='room:7a5a5a:floor:columns', chars=['guest:shock:hold:glass'], quads=[MO(700, 1220, .95, True)], shots='pcp'),
    dict(bg='room:8a4a4a:floor:window,curtain', mood='night', chars=['ty:worried:down', 'king:laugh:hold:glass'], bubble_char='ty', shots='wcxc'),
    dict(bg='burst:gold', chars=['kep:happy:hold:quill'], shots='wc'),
]
