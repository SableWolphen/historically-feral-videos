MOOD = 'adventure'
CAST = {'king': ('lion', {'outfit': 'coat', 'oc': '#2c4a8a', 'oc2': '#e8c040', 'hat': 'crown'}), 'adm': ('walrus', {'outfit': 'coat', 'oc': '#3a4a5a', 'oc2': '#e8c040', 'hat': 'tricorn'}), 's1': ('otter', {'outfit': 'tunic', 'oc': '#6a8ab0', 'hat': 'bandana'}), 's2': ('dog', {'outfit': 'tunic', 'oc': '#b0785a', 'hat': 'cap'}), 'jud': ('owl', {'outfit': 'coat', 'oc': '#5a3a3a', 'oc2': '#f4f4f4', 'hat': 'wig'}), 'des': ('beaver', {'outfit': 'apron', 'oc': '#8a6a4a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'props': [('ship', 540, 1250, 1.15)], 'shots': 'pp'},
    {'bg': 'room:d8c8a0:floor:columns,curtain', 'chars': ['king:shout:point'], 'bubble_char': 'king', 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['des:worried:chin'], 'props': [('ship', 810, 1120, 0.5)], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['s1:shock:cheer', 's2:shout:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['adm:shout:cheer'], 'bubble_char': 'adm', 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['adm:worried:hold:letter', 's1:gag:cover'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['s2:happy:cheer', 's1:happy:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:storm:sea', 'props': [('ship', 540, 1420, 1.1), ('water', 540, 1920, 1.0, {'v': 260, 'max': 560}, True)], 'shots': 'pp'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['jud:angry:point', 'adm:gag:shrug'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'props': [('ship', 540, 1250, 1.15)], 'shots': 'pp'},
]
GAG = [('sea|king@.27:laugh:cheer|', 'MY NEW SHIP!', 'Y', 'bell', ('ship', 0.72, 1130, 0.75)), ('storm||rain', 'GLUG GLUG...', 'B', 'crash splat down', ('ship', 0.5, 1200, 1.1, None, {'y': 1750, 'rot': 0.9, 'd': 2.2, 't': 0.2}), ('water', 0.5, 1920, 1.0, {'v': 120, 'max': 400}, {'z': 3}))]
T0 = 2.0
LINE = 'The king of Sweden built one of the most powerful warships in the world. It lasted less than a mile.'
