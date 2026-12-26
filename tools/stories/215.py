MOOD = 'serious'
MAPS = {1: (-5.5, 57.6, 7.0, [('Flannan Isles', -7.59, 58.28, 1), ('Glasgow', -4.25, 55.86, 0), ('Scotland', -4.2, 56.9, 2)], None)}
CAST = {'rel': ('husky', dict(outfit='coat', oc='#e0b03a', oc2='#a87a20', hat='fieldhat', hc='#e0b03a')), 'cap': ('seal', dict(outfit='coat', oc='#34487c', oc2='#1c2a54', hat='captain')), 'inv': ('owl', dict(outfit='suit', oc='#4a4a5a', glasses=True)), 'a': ('dog', dict(outfit='coat', oc='#4a5a7a', oc2='#2a3a54')), 'b': ('bear', dict(outfit='coat', oc='#5a4a4a', oc2='#3a2c30')), 'c': ('badger', dict(outfit='coat', oc='#4a6a5a', oc2='#2a4438'))}
N = 'sky:storm:sea'; D = dict(plain=1)
ROWS = [
    dict(bg='sky:night:sea:moon', props=[('lighthouse', 540, 1290, 1.15, D)], shots='pp'),
    dict(bg='map:scotland'),
    dict(bg=N, chars=['cap:worried:point'], props=[('lighthouse', 800, 1180, .55, D)], fx=['rain'], shots='wcw'),
    dict(bg='sky:snow:grass:hills', chars=['rel:shout:cheer'], props=[('door', 800, 1330, .95)], shots='wcw'),
    dict(bg='room:5a5a6a:floor:window', mood='night', props=[('clock', 540, 760, 1.5), ('lantern', 540, 1400, 1.4)], shots='pp'),
    dict(bg='room:5a5a6a:floor:window', mood='night', chars=['rel:worried:point'], props=[('coat', 800, 900, 1.0)], shots='wcw'),
    dict(bg='room:7a6a54:floor:shelf', chars=['inv:tired:hold:letter'], shots='wcw'),
    dict(bg=N, chars=['inv:shock:point'], props=[('rock', 800, 1400, 1.1)], fx=['rain'], shots='wcw'),
    dict(bg='sky:storm:sea', props=[('wave', 540, 1200, 1.3, '#3f7fa8')], fx=['rain'], shots='pp'),
    dict(bg='sky:dusk:grass:hills', chars=['a:smile:wave', 'b:smile:down', 'c:smile:wave'], shots='wcxw'),
]
