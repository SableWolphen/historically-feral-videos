MOOD = 'playful'
CAST = {
    'mrs': ('poodle', dict(outfit='dress', oc='#8a5a7a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'hook': ('fox', dict(outfit='coat', oc='#3a4a7a', oc2='#f4f1ea', hat='tophat')),
    'sw': ('rat', dict(outfit='tunic', oc='#3a3a44', hat='cap', hc='#2a2a34')),
    'sw2': ('weasel', dict(outfit='tunic', oc='#4a4450', hat='cap', hc='#2a2a34')),
    'bak': ('hamster', dict(outfit='apron', oc='#c8b49a', hat='chef')),
    'pas': ('rabbit', dict(outfit='apron', oc='#b8c4d0', hat='chef')),
    'duke': ('greyhound', dict(outfit='coat', oc='#4a2a5a', oc2='#e0b040', hat='wig')),
    'bank': ('boar', dict(outfit='coat', oc='#2a3a34', hat='tophat')),
    'mayor': ('walrus', dict(outfit='coat', oc='#a82a34', oc2='#e0b040', hat='tricorn')),
    'cop': ('dog', dict(outfit='coat', oc='#2a3a5a', hat='tophat')),
}
ROWS = [
    dict(bg='sky:day:street:euro', props=[('door', 540, 1330, 1.05)], shots='pp'),
    dict(bg='map:coast'),
    dict(bg='sky:dusk:street:euro', chars=['mrs:shock:down', 'sw:happy:hold:brush', 'sw2:happy:hold:brush'], shots='wcxw'),
    dict(bg='sky:day:street:euro', chars=['bak:happy:down', 'mrs:shock:cheer'], props=[('cake', 540, 1290, 1.0), ('cake', 210, 1290, .8), ('cake', 870, 1290, .8)], shots='wpx'),
    dict(bg='sky:day:street:euro', chars=['pas:happy:hold:tartplate', 'mrs:shock:cover'], props=[('tarts', 540, 1290, 1.0)], shots='wpcx'),
    dict(bg='sky:day:street:euro', chars=['duke:shock:hold:letter', 'bank:angry:hold:letter', 'mayor:shock:down'], bubble_char='duke', shots='wcx'),
    dict(bg='sky:sunset:street:euro', chars=['cop:tired:cheer', 'bak:happy:down', 'sw:happy:hold:brush', 'pas:happy:hold:tartplate'], shots='wcw'),
    dict(bg='room:6a5a4a:floor:window,curtain', chars=['hook:laugh:hold:letter'], shots='wcw'),
    dict(bg='burst:gold', chars=['hook:grin:hold:gold'], shots='wc'),
]
