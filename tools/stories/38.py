MOOD = 'mystery'
CAST = {
    'mary': ('fox', dict(outfit='dress', oc='#3a4a6a', oc2='#c9a14a', lashes=True, hairstyle='long', hair='#7a2a1a', fur='#c86a3a')),
    'byron': ('cat', dict(outfit='coat', oc='#1c1518', oc2='#f4f1ea', fur='#2b2730', light='#4a4452', hair='#1b181f', hairstyle='curly', eye='#6ab04a')),
    'percy': ('hare', dict(outfit='coat', oc='#4a5a3a', oc2='#f4f1ea', hairstyle='messy')),
    'polly': ('ferret', dict(outfit='coat', oc='#3a3448', oc2='#f4f1ea')),
    'farmer': ('dog', dict(outfit='tunic', oc='#7a6a4a', hat='fieldhat')),
}
ROWS = [
    dict(bg='room:4a3a4a:floor:window', chars=['mary:determined:hold:pen'], mood='night', fx=['flash'], animate=True, shots='wc'),
    dict(bg='map:island', labels=[('Mount Tambora', 540, 700), ('Indonesia', 540, 1500)], pin=(540, 960)),
    dict(bg='sky:snow:snow:hills', chars=['farmer:sad:down'], fx=['snow']),
    dict(bg='sky:storm:sea:mountains', props=[('house', 540, 1260, 1.1, '#e8dcc8')], fx=['rain'], shots='pp'),
    dict(bg='room:5a4a4a:floor:fireplace', chars=['byron:grin:point', 'percy:happy:down', 'polly:worried:down', 'mary:smile:down'], mood='night'),
    dict(bg='room:3a2a3a:floor:window', chars=['mary:shock:down'], mood='night', fx=['dark']),
    dict(bg='room:4a3a4a:floor:shelf', chars=['mary:smug:hold:paper'], mood='night'),
    dict(bg='room:4a3a4a:floor:fireplace', chars=['polly:determined:hold:pen', 'byron:smug:down'], mood='night'),
    dict(bg='burst:night', chars=['mary:happy:hold:paper']),
]
