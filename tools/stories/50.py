MOOD = 'serious'
CAST = {
    'vio': ('cat', dict(outfit='dress', oc='#2f3f5a', hairstyle='bun', hair='#6a3a24', lashes=True, fur='#a8a0ac')),
    'nurse': ('cat', dict(outfit='dress', oc='#7a93ac', hat='bonnet', hc='#f4efe4', lashes=True, fur='#a8a0ac')),
    'kid': ('cat', dict(outfit='tunic', oc='#a87a5a', lashes=True, fur='#a8a0ac', hair='#6a3a24')),
    'lady': ('rabbit', dict(outfit='coat', oc='#6a4a5a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'old': ('cat', dict(outfit='sweater', oc='#5a7a8a', hairstyle='bun', hair='#d8d4dc', lashes=True, fur='#b8b0bc')),
}
ROWS = [
    dict(bg='sky:day:sea', chars=['vio:determined:down'], props=[('ship', 620, 1090, 1.0, 'steam')], shots='wc'),
    dict(bg='room:c8a888:floor:window', chars=['kid:tired:down'], shots='wcw'),
    dict(bg='map:sea'),
    dict(bg='sky:night:sea:noclouds', props=[('ship', 400, 1200, 1.1, 'steam'), ('iceblock', 900, 1300, 1.0)], shots='pp'),
    dict(bg='sky:night:sea:noclouds', chars=['vio:worried:hold:baby'], props=[('ship', 780, 1080, .7, 'steam'), ('lifeboat', 540, 1560, 1.6, None, True)], shots='wc'),
    dict(bg='sky:sunset:sea', chars=['lady:determined:hold:baby', 'vio:shock:down'], shots='wxw'),
    dict(bg='map:sea'),
    dict(bg='sky:day:sea', chars=['nurse:shock:cheer'], props=[('ship', 800, 1090, .8, 'steam'), ('lifeboat', 240, 1260, .7)], shots='wcw'),
    dict(bg='sky:sunset:sea', chars=['old:smile:down'], props=[('ship', 760, 1100, .7, 'steam')], shots='wc'),
]
