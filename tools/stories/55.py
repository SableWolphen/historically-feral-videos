MOOD = 'playful'
CAST = {
    'nap': ('lynx', dict(outfit='military', oc='#4a5060', oc2='#f4f1ea', hat='bicorne', hc='#1c1518')),
    'ber': ('basset', dict(outfit='military', oc='#1f3a7a', oc2='#c62828', hairstyle='curly')),
    'off': ('fox', dict(outfit='military', oc='#1f3a7a', oc2='#c62828', hat='bicorne', hc='#1c1518')),
    'thi': ('greyhound', dict(outfit='military', oc='#2a3a5a', oc2='#e0b040', hairstyle='slick')),
}
B = lambda n=20, y=1330: ('bunnies', 540, y, 1.0, n, True)
ROWS = [
    dict(bg='sky:day:grass:hills', chars=['nap:shock:cheer'], props=[B(18, 1380)], shots='w'),
    dict(bg='map:europe'),
    dict(bg='sky:day:grass:hills:trees', chars=['ber:happy:hold:scroll', 'off:happy:down'], shots='wcxw'),
    dict(bg='sky:day:grass:hills:trees', props=[B(30, 1160)], shots='pp'),
    dict(bg='sky:day:grass:hills', chars=['nap:angry:fist', 'off:shock:cheer'], props=[B(18, 1420)], shots='wcxw'),
    dict(bg='sky:day:grass:hills', chars=['nap:shout:cheer'], props=[B(24, 1360)], bubble_char='nap', shots='wcw'),
    dict(bg='sky:sunset:grass:hills', chars=['ber:worried:shrug'], props=[('bunny', 260, 1500, 1.3, dict(sp=0), True), ('bunny', 820, 1520, 1.4, dict(sp=0, flip=True, c='#f0e4d0'), True)], shots='wcw'),
    dict(bg='room:8a7a6a:floor:shelf', chars=['thi:smug:hold:quill'], shots='wcw'),
    dict(bg='burst:gold', props=[B(16, 1330)], shots='p'),
]
