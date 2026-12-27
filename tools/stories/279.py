MOOD = 'playful'
CAST = {'kid': ('fox', {'outfit': 'sweater', 'oc': '#c8504a'}), 'mom': ('cat', {'outfit': 'dress', 'oc': '#5a8a7a', 'lashes': True}), 'man': ('retriever', {'outfit': 'suit', 'oc': '#4a5a7a'}), 'doc': ('owl', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True})}
MAPS = {}
ROWS = [
    {'bg': 'burst:blue', 'props': [('footbones', 540, 1400, 1.2)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['man:happy:point'], 'props': [('xraybox', 800, 1370, 0.75)], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'props': [('xraybox', 540, 1600, 1.4)], 'shots': 'pp'},
    {'bg': 'burst:green', 'chars': ['kid:laugh:cheer'], 'bubble_char': 'kid', 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['kid:grin:point', 'mom:happy:chin', 'man:smug:point'], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['kid:happy:cheer'], 'shots': 'wcw'},
    {'bg': 'burst:red', 'chars': ['doc:shock:point'], 'props': [('xraybox', 820, 1370, 0.7)], 'bubble_char': 'doc', 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['doc:worried:hold:paper'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['man:worried:down'], 'props': [('xraybox', 800, 1370, 0.75)], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['man:sad:cover'], 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['doc:determined:point'], 'props': [('gavel', 800, 1330, 0.8)], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['kid:gag:shrug', 'mom:gag:cover'], 'shots': 'wcxw'},
]
GAG = [('room|kid@.3:happy:point|', 'NEW SHOES!', 'W', 'step boing', ('xraybox', 0.72, 1560, 0.95, None, {'z': 0})), ('green|kid@.5:shock:cheer|flash', 'MY BONES?!', 'Y', 'zap boom', ('footbones', 0.5, 1900, 0.9, None, {'z': 3}))]
T0 = 2.0
LINE = 'You just want new shoes. So the store X-rays your feet.'
