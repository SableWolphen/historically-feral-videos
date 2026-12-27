MOOD = 'adventure'
CAST = {'cap': ('dog', {'outfit': 'uniform', 'oc': '#2a3a5a', 'oc2': '#e8c040'}), 'cop': ('wolf', {'outfit': 'uniform', 'oc': '#2a3a5a', 'oc2': '#e8c040', 'hat': 'captain'}), 'nig': ('otter', {'outfit': 'suit', 'oc': '#8a3a4a'}), 'fix': ('badger', {'outfit': 'apron', 'oc': '#4a6a8a', 'hat': 'cap'})}
MAPS = {}
ROWS = [
    {'bg': 'burst:blue', 'props': [('pilotout', 470, 1330, 1.15)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'props': [('airliner', 540, 960, 1.05)], 'shots': 'pp'},
    {'bg': 'burst:red', 'props': [('pilotout', 470, 1330, 1.15)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'burst:blue', 'chars': ['nig:determined:fist'], 'bubble_char': 'nig', 'shots': 'wcw'},
    {'bg': 'sky:storm:sea', 'props': [('pilotout', 470, 1200, 1.0)], 'shots': 'pp'},
    {'bg': 'burst:blue', 'chars': ['cop:determined:point'], 'shots': 'wcw'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['nig:sad:cover'], 'shots': 'wcw'},
    {'bg': 'burst:red', 'chars': ['cop:shout:point', 'nig:worried:fist'], 'bubble_char': 'cop', 'shots': 'wcxw'},
    {'bg': 'sky:storm:sea', 'chars': ['nig:tired:down'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['cop:shock:point'], 'props': [('airliner', 760, 600, 0.55)], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['cap:happy:cheer', 'nig:laugh:cheer'], 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'props': [('bolts', 540, 1230, 1.2)], 'shots': 'pp'},
]
GAG = [('bluex||', 'HOLD ON TO HIM!', 'Y', 'snap crash whoosh', ('pilotout', 0.44, 1330, 1.2, None, {'z': 0})), ('red|cop@.5:shock:point|', 'UH... CAPTAIN?', 'W', 'boing')]
T0 = 2.0
LINE = "You're flying a plane. And the window pops out. And your captain goes out with it."
