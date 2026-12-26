MOOD = 'serious'
CAST = {'ph': ('bear', {'outfit': 'tunic', 'oc': '#7a5a4a', 'hat': 'cap'}), 'p2': ('bear', {'outfit': 'suit', 'oc': '#3a4a5a', 'scar': True}), 'doc': ('owl', {'outfit': 'coat', 'oc': '#5a4a3a', 'oc2': '#e8dcc0', 'glasses': True}), 'w': ('dog', {'outfit': 'tunic', 'oc': '#6a7a5a', 'hat': 'cap'}), 'fr': ('goat', {'outfit': 'tunic', 'oc': '#8a6a4a'}), 'chi': ('fox', {'outfit': 'suit', 'oc': '#4a6a5a', 'acc': ('mustache',)})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:grass:hills', 'chars': ['p2:neutral:hold:mug'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['ph:happy:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'props': [('ironbar', 540, 1150, 1.1)], 'shots': 'pp'},
    {'bg': 'burst:red', 'props': [('ironbar', 540, 1000, 1.1, {'rot': -1.35})], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['w:shock:cheer', 'ph:neutral:wave'], 'bubble_char': 'w', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['ph:smug:down', 'doc:shock:cover'], 'bubble_char': 'ph', 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['doc:worried:chin'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['fr:worried:chin', 'p2:angry:down'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['chi:happy:wave', 'p2:happy:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['p2:smug:down'], 'props': [('ironbar', 820, 1200, 0.6, {'rot': -1.5})], 'shots': 'wcw'},
]
GAG = [('red||', 'BOOM!', 'Y', 'boom crash', ('ironbar', 0.5, 1500, 1.1, {'rot': -1.5}, {'y': 300, 'd': 1.0, 't': 0.15})), ('field|ph@.5:shock:down>neutral:wave|', "I'M FINE", 'W', 'boing')]
T0 = 2.0
LINE = "An iron bar went right through this man's head. And he sat up, and started talking."
