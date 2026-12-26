MOOD = 'playful'
CAST = {'blo': ('squirrel', {'outfit': 'tunic', 'oc': '#c83a4a', 'acc': ('mustache',)}), 'har': ('hamster', {'outfit': 'suit', 'oc': '#4a5a7a', 'hat': 'tophat'}), 'c1': ('dog', {'outfit': 'suit', 'oc': '#6a5a4a', 'hat': 'tophat'}), 'c2': ('sheep', {'outfit': 'dress', 'oc': '#8a6ab0', 'hat': 'bonnet', 'lashes': True})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'props': [('rope', 540, 1180, 1.0), ('stove', 540, 1130, 1.2)], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'chars': ['blo:smug:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'props': [('rope', 540, 1100, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:day:grass:trees', 'chars': ['c1:worried:point', 'c2:shock:cover'], 'bubble_char': 'c1', 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['blo:smug:cheer'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['blo:happy:point'], 'props': [('stove', 810, 1330, 0.95)], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['blo:grin:point', 'har:shock:cheer'], 'bubble_char': 'blo', 'shots': 'wcxw'},
    {'bg': 'sky:day:grass:trees', 'chars': ['blo:determined:point', 'har:worried:down'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['har:laugh:cheer', 'blo:smug:down'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['blo:happy:wave'], 'shots': 'wcw'},
]
GAG = [('sky:day:sea|blo@.5:happy:wave|', 'BREAKFAST!', 'Y', 'bell', ('rope', 0.5, 1560, 1.0, None, {'z': 0}), ('stove', 0.86, 1500, 0.85, None, {'z': 3})), ('red|c2@.27:shock:cover c1@.74:shout:cheer|', 'ON A ROPE?!', 'W', 'boing')]
T0 = 2.0
LINE = 'This man walked out on a rope over the Niagara River. And stopped in the middle, to cook an omelet.'
