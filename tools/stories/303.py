"""Leonid Rogozov. One moment at a time; explained only at the end."""
MOOD = 'serious'; HOOK_SIZE = 200; MUSIC = .11
r = lambda bg, chars=(), props=(), shots='wc', **k: dict(bg=bg, chars=list(chars), props=list(props), shots=shots, mood=k.pop('mood', 'day'), **k)
name = lambda txt, s=1.3, x=540, y=1400: [('board', x, y, s, txt)]
A = 'sky:day:snow:hills'; B = 'sky:night:snow:hills'; R = 'room:a8b8c4:floor:window'; O = 'room:5a6a7a:floor'
CAST = {'leo': ('wolf', dict(outfit='sweater', oc='#3a5a7a')), 'sur': ('wolf', dict(outfit='smock', oc='#dfe8ee', hat='chef' if False else 'bandana', hc='#dfe8ee')), 'wea': ('owl', dict(outfit='sweater', oc='#7a4a3a', glasses=True)), 'dri': ('bear', dict(outfit='sweater', oc='#4a6a4a', hat='furhat'))}
ROWS = [
    r(O, ['sur:determined:hold:scissors'], shots='wcw', mood='night'), r(A, ['leo:worried:cover'], shots='wcw', fx=['snow']), r(R, ['leo:worried:cover'], shots='cw'), r(R, ['leo:worried:shrug', 'wea:worried:down'], shots='wcx'), r(B, ['dri:worried:cover'], shots='wc', mood='night', fx=['snow']),
    r(R, ['wea:shock:point', 'dri:shock:shrug'], shots='wcx'), r(O, ['wea:worried:down', 'dri:worried:down'], [('optools', 540, 1620, 1.0)], shots='wxp', mood='night', focus=(540, 1450)), r(O, ['sur:determined:point', 'wea:shock:cover'], shots='wcx', mood='night'), r(O, ['sur:worried:chin'], shots='cw', mood='night'), r(O, props=[('optools', 540, 1420, 1.25)], shots='pq', mood='night', focus=(540, 1300)),
    r(O, props=[('opmirror', 540, 1400, 1.2)], shots='pq', mood='night', focus=(540, 900)), r(O, ['sur:determined:fist'], shots='cw', mood='night'), r(O, ['sur:shock:cover', 'dri:shock:cover'], shots='cwx', mood='night'), r(O, ['sur:tired:down'], shots='wcw', mood='night'), r(O, ['sur:shock:point'], shots='cw', mood='night'),
    r(O, props=[('stitches', 540, 1300, 1.25)], shots='pq', mood='night', focus=(540, 1020)), r(R, ['leo:happy:wave', 'wea:happy:cheer'], shots='wcx'), r(A, props=name('ANTARCTICA/1961'), shots='p', fx=['snow']), r(A, ['leo:smile:shrug'], shots='wcw')]
