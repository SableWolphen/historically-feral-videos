MOOD = 'adventure'
CAST = {'poo': ('panda', {'outfit': 'tunic', 'oc': '#5a7a9a'}), 'wet': ('panda', {'outfit': 'none'}), 'nav': ('bulldog', {'outfit': 'uniform', 'oc': '#e8ecf4', 'oc2': '#2c3a5a', 'hat': 'captain'}), 'f1': ('otter', {'outfit': 'sweater', 'oc': '#c8a04a', 'hat': 'cap'}), 'king': ('lion', {'outfit': 'coat', 'oc': '#8a2a34', 'oc2': '#e8c040', 'hat': 'crown'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'chars': ['poo:worried:cover'], 'props': [('raft', 540, 1560, 1.7, None, True)], 'shots': 'wcw'},
    {'bg': 'sky:night:sea:moon', 'props': [('ship', 540, 1240, 1.1, 'steam'), ('fire', 540, 1330, 0.8)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:night:sea:moon', 'chars': ['poo:sad:down'], 'props': [('raft', 540, 1560, 1.7, None, True)], 'bubble_char': 'poo', 'shots': 'wcw'},
    {'bg': 'sky:storm:sea', 'chars': ['poo:determined:hold:pail'], 'fx': ['rain'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'props': [('cod', 540, 1180, 0.95)], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'chars': ['poo:shout:cheer'], 'props': [('ship', 830, 1100, 0.45, 'steam')], 'bubble_char': 'poo', 'shots': 'wcw'},
    {'bg': 'sky:storm:sea', 'chars': ['poo:shock:cover'], 'props': [('plane', 800, 820, 0.8)], 'fx': ['rain', 'flash'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['f1:shock:point', 'poo:tired:wave'], 'shots': 'wcxw'},
    {'bg': 'room:d8c8a0:floor:columns,curtain', 'chars': ['king:happy:point', 'poo:happy:down'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['poo:smile:wave'], 'shots': 'wcw'},
]
GAG = [('storm|poo@.5:shout:cheer|rain', 'HELP!', 'R', 'boom crash', ('raft', 0.5, 1560, 1.7, None, {'z': 3}), ('wave', 1.5, 1650, 0.9, '#3f7fa8', {'x': 1.05, 'd': 1.8})), ('sea|poo@.5:tired:down|', 'DAY 133', 'W', 'down', ('raft', 0.5, 1560, 1.7, None, {'z': 3}))]
T0 = 2.0
LINE = 'This man was lost at sea, on a tiny raft. All alone. For a hundred and thirty three days.'
