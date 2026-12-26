MOOD = 'adventure'
CAST = {'ann': ('goat', {'outfit': 'dress', 'oc': '#4a4a7a', 'hat': 'bonnet', 'lashes': True}), 'fr': ('dog', {'outfit': 'suit', 'oc': '#6a5a4a', 'hat': 'cap'}), 'cat': ('cat', {'outfit': 'none'}), 'man': ('jackal', {'outfit': 'suit', 'oc': '#4a2a3a', 'hat': 'tophat', 'acc': ('mustache',)})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'props': [('falls', 540, 900, 1.0), ('barrel2', 540, 1000, 1.0, {'spin': 2.5})], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['ann:worried:chin'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['ann:determined:point'], 'bubble_char': 'ann', 'shots': 'wcw'},
    {'bg': 'room:a8825a:floor:window', 'chars': ['ann:happy:point'], 'props': [('barrel2', 810, 1300, 0.62)], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['cat:angry:down'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['fr:worried:cover', 'ann:determined:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'props': [('falls', 540, 900, 1.0), ('barrel2', 540, 1000, 1.0, {'spin': 2.5})], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'chars': ['fr:shock:cheer', 'ann:tired:wave'], 'bubble_char': 'fr', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['man:smug:hold:cash', 'ann:angry:fist'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['ann:smug:shrug'], 'shots': 'wcw'},
]
GAG = [('sky:day:sea||', 'AAAAAH!', 'R', 'whoosh down', ('falls', 0.5, 1000, 1.0), ('barrel2', 0.5, 560, 1.05, {'spin': 4}, {'y': 1500, 'd': 1.8, 't': 0.15, 'z': 3})), ('gold|ann@.5:smug:cheer|', 'SHE IS 63!', 'Y', 'splat bell')]
T0 = 2.0
LINE = 'This teacher went over Niagara Falls in a barrel. On her sixty third birthday.'
