MOOD = 'playful'
CAST = {'mil': ('raccoon', {'outfit': 'suit', 'oc': '#3a3a5a', 'hat': 'tophat', 'acc': ('mustache',)}), 'law': ('owl', {'outfit': 'suit', 'oc': '#5a4a3a', 'glasses': True}), 'pre': ('sheep', {'outfit': 'coat', 'oc': '#2a2a34', 'oc2': '#f4f4f4'}), 'a1': ('wolf', {'outfit': 'suit', 'oc': '#6a4a4a'}), 'a2': ('boar', {'outfit': 'suit', 'oc': '#4a6a5a'}), 'm1': ('rabbit', {'outfit': 'dress', 'oc': '#c87a8a', 'lashes': True}), 'm2': ('fox', {'outfit': 'dress', 'oc': '#6a8ac0', 'lashes': True}), 'jud': ('walrus', {'outfit': 'coat', 'oc': '#8a2a34', 'oc2': '#f4f4f4', 'hat': 'wig'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:street:euro', 'chars': ['m1:grin:hold:baby', 'm2:determined:hold:baby'], 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['mil:smug:hold:pen'], 'shots': 'wcw'},
    {'bg': 'room:8a7058:floor:shelf', 'chars': ['law:shock:hold:scroll'], 'bubble_char': 'law', 'shots': 'wcw'},
    {'bg': 'sky:day:sand:sun', 'chars': ['a1:angry:point', 'a2:angry:fist'], 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['pre:shock:hold:mug'], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'props': [('cash', 540, 1320, 1.7)], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'mood': 'night', 'chars': ['m1:sad:hold:baby'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['a1:happy:hold:newspaper', 'm2:worried:hold:baby'], 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['jud:neutral:point', 'law:tired:shrug'], 'bubble_char': 'jud', 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['m1:happy:hold:cash', 'm2:happy:cheer'], 'shots': 'wcxw'},
]
GAG = [('street|m1@.28:grin:hold:baby>shout:hold:baby! m2@.74:determined:hold:baby!|', 'READY, SET...', 'Y', 'bell step step step'), ('gold|mil@.5:laugh:cheer|', 'MOST BABIES WINS!', 'R', 'boing', ('cash', 0.5, 1720, 1.5, None, {'z': 3}))]
T0 = 2.0
LINE = 'This rich man left his fortune to whoever could have the most babies.'
