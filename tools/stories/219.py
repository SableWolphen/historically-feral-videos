MOOD = 'adventure'
MAPS = {1: (-2.0, 57.0, 9.0, [('Peterhead', -1.78, 57.5, 1), ('Edinburgh', -3.19, 55.95, 0), ('Scotland', -4.4, 56.9, 2)], None)}
CAST = {'cap': ('wolf', dict(outfit='coat', oc='#4a5564', oc2='#2e3644', hat='captain')), 'sa': ('dog', dict(outfit='sweater', oc='#5a6a7a')), 'sb': ('otter', dict(outfit='sweater', oc='#6a5a5a', hat='cap', hc='#3a3a44')), 'br': ('bulldog', dict(outfit='coat', oc='#34487c', oc2='#1c2a54', hat='captain'))}
I = 'room:5f6c7a:floor:bars'
ROWS = [
    dict(bg=I, props=[('toilet', 540, 1290, 1.05, dict(burst=1, shake=5))], shots='pp'),
    dict(bg='map:scotland'),
    dict(bg=I, chars=['sa:happy:point'], props=[('toilet', 800, 1360, .68, dict(spin=1))], shots='wcw'),
    dict(bg=I, chars=['sb:worried:chin'], props=[('toilet', 800, 1360, .68, dict(spin=0))], shots='wcw'),
    dict(bg=I, chars=['sb:shock:cheer'], props=[('toilet', 800, 1360, .68, dict(burst=1, shake=7)), ('water', 540, 1920, 1.0, dict(v=170, max=420), True)], shots='wcw'),
    dict(bg=I, mood='night', chars=['sa:gag:cover', 'sb:gag:cover'], fx=['stink'], shots='wcxw'),
    dict(bg=I, chars=['cap:shout:point'], fx=['stink'], bubble_char='cap', shots='wcw'),
    dict(bg='sky:storm:sea', chars=['br:angry:point'], props=[('sub', 760, 1240, .6)], fx=['flash'], shots='wcw'),
    dict(bg='room:8a8070:floor:shelf', chars=['cap:worried:shrug', 'br:angry:chin'], bubble_char='cap', shots='wcxw'),
    dict(bg='sky:sunset:sea:sun', chars=['cap:tired:shrug', 'sb:sad:down'], shots='wcxw'),
]
