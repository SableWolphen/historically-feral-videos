MOOD = 'playful'
CAST = {
    'cat1': ('cat', dict(outfit='coat', oc='#2a2638', oc2='#f4f1ea', fur='#c9b8a8', hair='#6b5a4a', hairstyle='slick', acc=('mustache',))),
    'cat2': ('cat', dict(outfit='coat', oc='#4a2a3a', oc2='#f4f1ea', fur='#8a7a6a', hair='#3a2a22', hairstyle='curly')),
    'cat3': ('cat', dict(outfit='tunic', oc='#5a6a4a', fur='#d9a868', hair='#8a5a2a', glasses=True)),
    'bull': ('bulldog', dict(outfit='military', oc='#7a2a2a', oc2='#3a2a22', hat='tricorn', hc='#2a2026')),
    'bull2': ('bulldog', dict(outfit='coat', oc='#3a4a2a', hat='fieldhat', hc='#3a3020', fur='#b89a7a')),
}
ROWS = [
    dict(bg='speed:8bc8e4', chars=['cat1:shock:cheer', 'cat2:shock:cheer', 'cat3:shock:cheer'], shots='wcx'),
    dict(bg='map:continent', labels=[('Bohemia', 540, 800), ('Prague', 560, 1060)], pin=(600, 1000)),
    dict(bg='room:a8a0b0:floor:window,columns', chars=['bull:angry:point', 'cat1:worried:hold:paper', 'cat2:worried:down']),
    dict(bg='room:a8a0b0:floor:window', chars=['bull:angry:cheer', 'bull2:angry:fist', 'cat1:shock:cheer']),
    dict(bg='sky:day:mud:hills', chars=['cat1:sleep:down', 'cat2:shock:down', 'cat3:worried:down'], shots='wcxw'),
    dict(bg='sky:day:grass:hills', chars=['cat1:happy:cheer'], fx=['sparkles'], animate=True),
    dict(bg='sky:day:mud:hills', chars=['cat2:gag:cover'], fx=['stink'], animate=True),
    dict(bg='sky:sunset:grass:mountains', chars=['bull:determined:fist', 'bull2:angry:fist', 'cat1:sad:down']),
    dict(bg='room:a8a0b0:floor:window', chars=['cat3:smug:chin'], shots='wc'),
]
