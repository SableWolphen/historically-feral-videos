MOOD = 'adventure'
CAST = {
    'major': ('wolf', dict(outfit='military', oc='#6b6a3f', oc2='#4a3a2a', hat='brodie', hc='#5a6a3f', glasses=True, fur='#7a7480', hairstyle=None)),
    'sol': ('bear', dict(outfit='military', oc='#6b6a3f', oc2='#4a3a2a', hat='brodie', hc='#5a6a3f')),
    'hq': ('bulldog', dict(outfit='military', oc='#5a5a3a', oc2='#3a2a22', hat='police', hc='#5a5a3a', acc=('medals',))),
}
ROWS = [
    dict(bg='sky:storm:mud:pines', chars=['major:worried:hold'], birds=[('pigeon', 830, 900, 0.8)], shots='wp'),
    dict(bg='map:continent', labels=[('France', 540, 700), ('Argonne Forest', 560, 1150)], pin=(560, 1050)),
    dict(bg='sky:storm:mud:pines', chars=['sol:worried:down', 'major:worried:chin'], fx=['flash'], animate=True),
    dict(bg='sky:storm:mud:pines', chars=['major:determined:hold:paper'], birds=[('pigeon', 300, 500, 0.6), ('pigeon', 760, 420, 0.6)], shots='wp'),
    dict(bg='sky:storm:mud:pines', birds=[('pigeon', 540, 760, 1.4)], props=[('paper', 540, 1300, 1.1)], focus=(540, 760), shots='pq'),
    dict(bg='sky:storm:mud:pines', birds=[('pigeon', 540, 700, 1.2)], fx=['flash'], animate=True, focus=(540, 700), shots='pqp'),
    dict(bg='room:7a6a4a:floor:window', chars=['hq:shock:hold:paper', 'sol:happy:cheer']),
    dict(bg='burst:gold', birds=[('pigeon', 520, 1050, 1.6, dict(medal=True))], shots='pq', focus=(540, 1050)),
    dict(bg='room:e8e2d6:floor:columns', birds=[('pigeon', 540, 1090, 1.3, dict(medal=True))], shots='pq', focus=(540, 1000)),
]
