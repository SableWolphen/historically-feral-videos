MOOD = 'playful'
CAST = {
    'jackson': ('wolf', dict(outfit='coat', oc='#1c1518', oc2='#f4f1ea', fur='#9a98a0', hair='#f4f1ea', hairstyle='messy')),
    'min': ('goat', dict(outfit='coat', oc='#1c1518', acc=('beard',))),
    'mourn': ('dog', dict(outfit='dress', oc='#1c1518', hat='bonnet', hc='#1c1518', lashes=True)),
    'mourn2': ('cat', dict(outfit='suit', oc='#1c1518', hat='tophat')),
    'kid': ('goat', dict(outfit='coat', oc='#1c1518', fur='#f4f1ea')),
    'owl': ('owl', dict(outfit='coat', oc='#3a4a3a', glasses=True, hairstyle=None)),
    'owl2': ('owl', dict(outfit='coat', oc='#4a3a4a', glasses=True, hairstyle=None, fur='#8a7a6a')),
}
P = ('parrot', 500, 1000, 1.2, dict(ex='shout'))
PP = [('perch', 540, 1205, 1.2)]
ROWS = [
    dict(bg='room:6a5a4a:floor:window', chars=['mourn:shock:cover', 'mourn2:shock:down'], birds=[('parrot', 540, 700, 0.8, dict(ex='shout'))]),
    dict(bg='map:continent', labels=[('Tennessee', 540, 900), ('The Hermitage', 560, 1150)], pin=(560, 1070)),
    dict(bg='room:8a6a4a:floor:fireplace', chars=['jackson:angry:point'], birds=[('parrot', 860, 448, 0.68)]),
    dict(bg='sky:day:grass:trees', chars=['min:sad:hold:scroll', 'mourn:sad:down', 'mourn2:sad:down']),
    dict(bg='room:6a5a4a:floor:window', birds=[P], props=PP, focus=(560, 980), shots='pqp', say=('@#$%!', 560, 420, 690, 760)),
    dict(bg='room:6a5a4a:floor:window', chars=['mourn2:shock:down', 'mourn:gag:cover'], birds=[('parrot', 540, 700, 0.8, dict(ex='shout'))]),
    dict(bg='room:6a5a4a:floor:shelf', chars=['min:smug:hold:pen'], shots='wc'),
    dict(bg='room:6a5a4a:floor:shelf', chars=['owl:shrug:shrug', 'owl2:smug:shrug']),
    dict(bg='burst:gold', birds=[('parrot', 500, 1000, 1.2)], props=PP, focus=(560, 1000), shots='pq'),
]
