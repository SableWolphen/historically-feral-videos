MOOD = 'mystery'
CAST = {
    'crick': ('bear', dict(outfit='apron', oc='#6b5a4a', hat='cap', hc='#4a4a4a')),
    'boss': ('bulldog', dict(outfit='suit', oc='#3a3448', hat='tophat')),
    'mum': ('rabbit', dict(outfit='dress', oc='#8a7a6a', hat='bonnet', hc='#c9bfae', lashes=True)),
    'kid': ('mouse', dict(outfit='tunic', oc='#6b5a4a')),
    'coroner': ('owl', dict(outfit='coat', oc='#2a2026', hat='wig', glasses=True, hairstyle=None)),
}
ROWS = [
    dict(bg='sky:day:street:euro', props=[('wave', 540, 1350, 1.4)], shots='pp'),
    dict(bg='room:8a6a4a:floor:window', props=[('vat', 540, 1300, 1.1), ('barrel', 180, 1350, 0.8), ('barrel', 900, 1350, 0.8)], shots='pp'),
    dict(bg='room:8a6a4a:floor:window', chars=['crick:worried:point', 'boss:smug:chin'], props=[('vat', 760, 1250, 1.0)]),
    dict(bg='room:8a6a4a:floor', props=[('vat', 300, 1250, 0.9), ('vat', 760, 1250, 0.9), ('wave', 540, 1450, 1.0)], fx=['flash'], animate=True, shots='pp'),
    dict(bg='sky:day:street:euro', props=[('wave', 540, 1350, 1.5), ('barrel', 300, 1150, 0.8), ('barrel', 760, 1100, 0.7)], shots='pp'),
    dict(bg='sky:night:street:euro', chars=['mum:shock:hold', 'kid:worried:down'], fx=['dark']),
    dict(bg='room:5a4a3a:floor:shelf', chars=['coroner:determined:down', 'boss:smug:down'], bubble_char='coroner'),
    dict(bg='burst:sunset', props=[('vat', 540, 1500, 1.1)], shots='p'),
    dict(bg='sky:dusk:street:euro', chars=['kid:sad:down'], shots='w'),
]
