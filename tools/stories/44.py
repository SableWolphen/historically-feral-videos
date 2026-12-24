MOOD = 'playful'
CAST = {
    'b1': ('badger', dict(outfit='tunic', oc='#8a6a4a', hat='cap', hc='#6b4a33')),
    'b2': ('beaver', dict(outfit='tunic', oc='#5a6a8a', oc2='#6b4a33')),
    'eng': ('owl', dict(outfit='coat', oc='#e8742a', hat='hardhat', hairstyle=None)),
    'tour': ('otter', dict(outfit='sweater', oc='#3d7fd1', hold='phone')),
}
T = lambda ang, x=540, y=1500, s=0.95: ('tower', x, y, s, ang)
ROWS = [
    dict(bg='sky:day:grass:hills', props=[T(0.12, 540, 1450, 1.0)], chars=['b1:worried:shrug'], shots='pw'),
    dict(bg='map:continent', labels=[('Italy', 600, 900), ('Pisa', 420, 760)], pin=(420, 700)),
    dict(bg='plain:7a5e44:4a3a2a', props=[T(0.08, 540, 1100, 0.9)], shots='pp'),
    dict(bg='sky:sunset:grass:hills', chars=['b1:sad:down', 'b2:sad:down'], props=[T(0.05, 820, 1300, 0.5)]),
    dict(bg='sky:day:grass:hills', props=[T(0.05, 540, 1450, 0.75)], fx=[], shots='pp'),
    dict(bg='sky:day:grass:hills', chars=['b2:determined:point', 'b1:happy:down'], props=[T(0.08, 540, 1200, 0.5)]),
    dict(bg='sky:day:grass:hills', props=[T(0.09, 540, 1500, 1.0)], shots='pp'),
    dict(bg='sky:day:grass:hills', chars=['eng:determined:point'], props=[T(0.07, 820, 1300, 0.55)]),
    dict(bg='burst:gold', chars=['tour:grin:cheer'], props=[T(0.07, 760, 1500, 0.6)]),
]
