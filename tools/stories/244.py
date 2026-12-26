MOOD = 'adventure'
CAST = {'sim': ('cat', {'outfit': 'none', 'fur': '#2a2a34', 'light': '#f4f4f4'}), 'off': ('cat', {'outfit': 'uniform', 'oc': '#e8ecf4', 'oc2': '#2c3a5a', 'hat': 'captain', 'fur': '#2a2a34', 'light': '#f4f4f4'}), 'cap': ('dog', {'outfit': 'uniform', 'oc': '#2c3a5a', 'oc2': '#e8c040', 'hat': 'captain'}), 'med': ('otter', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8'}), 'sa': ('raccoon', {'outfit': 'uniform', 'oc': '#6a8ab0', 'oc2': '#f4f4f4'})}
MAPS = {}
ROWS = [
    {'bg': 'burst:gold', 'chars': ['off:determined:cheer'], 'props': [('medal', 820, 1330, 1.5)], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['sa:happy:point', 'sim:smug:down'], 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['cap:happy:chin', 'sim:sleep:down'], 'shots': 'wcxw'},
    {'bg': 'sky:storm:sea', 'props': [('ship', 540, 1240, 1.1, 'steam'), ('fire', 620, 1330, 0.6)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['sim:tired:down', 'med:worried:chin'], 'shots': 'wcxw'},
    {'bg': 'room:a8bcc8:floor:window', 'mood': 'night', 'chars': ['med:shock:chin'], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'props': [('rats', 540, 1260, 1.1, {'n': 6, 'run': 420, 'tail': 1})], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['sim:determined:fist'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['sa:happy:cheer', 'off:smug:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'props': [('grave', 540, 1360, 1.5, {'txt': 'ABLE/SEACAT/SIMON'})], 'shots': 'pp'},
]
GAG = [('storm|sim@.5:determined:fist|flash rain', 'BOOM!', 'Y', 'boom crash'), ('gold|off@.5:smug:cheer|', 'WAR HERO!', 'R', 'bell bell', ('medal', 0.8, 1300, 1.7, None, {'z': 3}))]
T0 = 2.0
LINE = 'Only one cat has ever won this medal for bravery in a war. And he earned it.'
