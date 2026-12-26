MOOD = 'serious'
MAPS = {1: (-71.55, 41.7, 1.6, [('Exeter', -71.54, 41.58, 1), ('Providence', -71.41, 41.82, 0), ('Rhode Island', -71.6, 41.72, 2)], None)}
CAST = {'mer': ('rabbit', dict(outfit='dress', oc='#8a9ac8', lashes=True, hairstyle='long')), 'dad': ('goat', dict(outfit='suit', oc='#4a3a34', hat='fieldhat', hc='#3a2e2a')), 'ed': ('rabbit', dict(outfit='tunic', oc='#7a8a6a')), 'n1': ('bulldog', dict(outfit='coat', oc='#5a3a3a', oc2='#3a2428', hat='cap', hc='#2e2a34')), 'n2': ('sheep', dict(outfit='dress', oc='#5a4a6a', lashes=True, hat='bonnet')), 'doc': ('owl', dict(outfit='suit', oc='#3a4a5a', glasses=True)), 'bram': ('bear', dict(outfit='suit', oc='#2a2430', acc=('beard',)))}
G = 'sky:night:grass:trees:moon'; O = 'sky:dusk:grass:trees'
ROWS = [
    dict(bg=G, props=[('grave', 540, 1330, 1.5, dict(txt='MERCY/BROWN/1892'))], shots='pp'),
    dict(bg='map:ri'),
    dict(bg='room:7a6a5a:floor:window,curtain', mood='night', chars=['mer:sad:down', 'ed:tired:down'], shots='wcxw'),
    dict(bg=G, chars=['n1:angry:point', 'n2:shock:cover'], bubble_char='n1', shots='wcxw'),
    dict(bg=O, chars=['dad:sad:down'], props=[('grave', 800, 1370, .85, dict(txt='R.I.P.'))], shots='wcw'),
    dict(bg=O, chars=['n2:shock:cover', 'n1:shock:cheer', 'doc:neutral:down'], shots='wcxw'),
    dict(bg='sky:snow:snow:trees', chars=['doc:determined:shrug', 'n1:angry:down'], fx=['snow'], shots='wcxw'),
    dict(bg='sky:night:grass:trees', chars=['ed:sad:hold:mug'], props=[('fire', 800, 1400, .8)], shots='wcw'),
    dict(bg='room:c8d0d4:floor:shelf', chars=['doc:sad:point'], shots='wcw'),
    dict(bg='room:5a4a5a:floor:shelf', mood='night', chars=['bram:determined:hold:newspaper'], shots='wcw'),
]
