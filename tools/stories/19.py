MOOD = 'playful'
CAST = {
    'cal': ('jackal', dict(outfit='toga', oc2='#6b2a7a', hat='laurel', fur='#d9c9a8', light='#f6efe2', hair='#3e2f28', eye='#7ab8e0')),
    'sen': ('badger', dict(outfit='toga', oc2='#c62828', fur='#8a8892')),
    'sen2': ('badger', dict(outfit='toga', oc2='#c62828', fur='#a8a0a0', glasses=True)),
    'slave': ('mouse', dict(outfit='tunic', oc='#c9a27a')),
    'owl': ('owl', dict(outfit='coat', oc='#3a4a3a', glasses=True, hairstyle=None)),
}
H = ('horse', 540, 1170, 1.1, '#7a4428', dict(tack='#6b2a7a'))
ROWS = [
    dict(bg='room:e8dcc8:floor:columns', quads=[H], props=[('sparkles', 540, 900, 1.0)], animate=True, focus=(700, 1000), shots='pq'),
    dict(bg='map:sea', labels=[('Rome', 540, 1600), ('Italy', 540, 1800)], pin=(540, 1560)),
    dict(bg='room:e8dcc8:floor:columns', quads=[H], chars=[], focus=(700, 1000), shots='pqp'),
    dict(bg='sky:day:grass:roman', quads=[('horse', 400, 1260, 0.9, '#7a4428', dict(tack='#6b2a7a'))], chars=[], props=[('house', 800, 1240, 0.9, '#e9c9a0')], shots='pp'),
    dict(bg='sky:night:street:roman', chars=['sen:angry:fist', 'slave:worried:cover'], fx=['dark']),
    dict(bg='room:e8dcc8:floor:columns', chars=['sen:shock:down', 'sen2:shock:point', 'cal:smug:wave']),
    dict(bg='room:6a5a4a:floor:shelf', chars=['owl:determined:hold:scroll']),
    dict(bg='sky:night:grass:roman', quads=[('horse', 540, 1250, 0.9, '#7a4428', dict(tack='#6b2a7a'))], chars=[], fx=['dark'], shots='pp'),
    dict(bg='burst:gold', quads=[('horse', 470, 1330, 1.15, '#7a4428', dict(tack='#6b2a7a'))], shots='p'),
]
