MOOD = 'mystery'
G = dict(fur='#8fc06a', light='#d8f0b8', hair='#4f8a44', outfit='tunic')
CAST = {
    'girl': ('cat', dict(G, oc='#7a5a8a', lashes=True, hairstyle='long')),
    'boy': ('cat', dict(G, oc='#5a6a8a', hairstyle='messy')),
    'girl2': ('cat', dict(outfit='dress', oc='#a8623a', lashes=True, hairstyle='long', fur='#e2c49a', light='#fbf0dc', hair='#8a5a34')),
    'bad': ('badger', dict(outfit='tunic', oc='#7a5a3a', hat='cap', hc='#6a4a34')),
    'rab': ('rabbit', dict(outfit='dress', oc='#8a7a5a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'monk': ('mouse', dict(outfit='robe', oc='#5a4434', glasses=False)),
}
ROWS = [
    dict(bg='sky:dusk:grass:hills', chars=['boy:worried:down', 'girl:worried:down'], shots='wcx'),
    dict(bg='map:coast'),
    dict(bg='sky:sunset:grass:hills:trees', chars=['bad:shock:point', 'girl:worried:down', 'boy:sad:down'], shots='wcx'),
    dict(bg='room:8a6a4a:floor:fireplace', chars=['girl:grin:hold:beans', 'boy:happy:hold:beans'], shots='wcx'),
    dict(bg='sky:night:grass:hills', chars=['girl:sad:down'], shots='wc'),
    dict(bg='room:8a6a4a:floor:fireplace', chars=['rab:smile:point', 'girl2:neutral:down'], bubble_char='rab', shots='wcx'),
    dict(bg='sky:dusk:grass:mountains', chars=['girl:worried:down', 'boy:shock:point'], shots='pwcw'),
    dict(bg='room:6a5a4a:floor:stone,window', chars=['monk:determined:hold:quill'], shots='wcwc'),
    dict(bg='sky:dusk:grass:hills:trees', chars=['girl2:smile:down'], shots='wc'),
]
