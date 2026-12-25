MOOD = 'playful'
CAST = {
    'cole': ('hare', dict(outfit='coat', oc='#3a5a4a', oc2='#c8323a')),
    'art': ('otter', dict(outfit='apron', oc='#c8b49a')),
    'lady': ('poodle', dict(outfit='dress', oc='#6a4a7a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'man': ('goat', dict(outfit='coat', oc='#2a2630', oc2='#f4f1ea', hat='tophat')),
    'shop': ('mouse', dict(outfit='apron', oc='#8ab0c8', lashes=True)),
}
ROWS = [
    dict(bg='room:a87a6a:floor:window,curtain', chars=['lady:shock:hold:card', 'man:shock:cover'], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='room:9a7a5a:floor:shelf', chars=['cole:tired:hold:letter'], props=[('paper', 230, 1360, 1.2, None, True), ('paper', 840, 1400, 1.3, None, True), ('paper', 700, 1300, 1.0, None, True)], shots='wcwc'),
    dict(bg='room:c8a070:floor:window', chars=['cole:happy:point', 'art:grin:hold:card'], shots='wcxw'),
    dict(bg='room:a8886a:floor:shelf', chars=['shop:happy:hold:card', 'cole:smug:hold:coin'], shots='wcxw'),
    dict(bg='room:7a5a5a:floor:fireplace', chars=['art:worried:down'], props=[('bigcard', 540, 1270, 1.0)], shots='pcpc'),
    dict(bg='sky:day:street:euro', chars=['man:angry:fist', 'lady:angry:hold:newspaper'], shots='wcxw'),
    dict(bg='room:c8a070:floor:window', chars=['art:tired:hold:pen'], fx=[], props=[('clock', 260, 620, 1.0)], shots='wcw'),
    dict(bg='burst:gold', chars=['cole:smug:hold:card'], shots='wcw', lower=140),
]
