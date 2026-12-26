MOOD = 'adventure'
CAST = {'dri': ('beaver', {'outfit': 'tunic', 'oc': '#d88a3a', 'hat': 'hardhat'}), 'd2': ('dog', {'outfit': 'tunic', 'oc': '#4a7a9a', 'hat': 'hardhat'}), 'min': ('badger', {'outfit': 'tunic', 'oc': '#6a6a5a', 'hat': 'hardhat'}), 'fis': ('otter', {'outfit': 'tunic', 'oc': '#c85a4a', 'hat': 'fieldhat'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'props': [('whirl', 540, 1230, 1.15)], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'chars': ['dri:happy:point', 'd2:happy:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['d2:worried:shrug', 'dri:shock:cover'], 'bubble_char': 'd2', 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['min:shock:cheer'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'props': [('whirl', 540, 1230, 1.15)], 'shots': 'pp'},
    {'bg': 'sky:storm:sea', 'props': [('whirl', 540, 1230, 1.15)], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'props': [('falls', 540, 900, 1.0)], 'shots': 'pp'},
    {'bg': 'burst:gold', 'chars': ['min:laugh:cheer', 'fis:tired:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['fis:shock:point'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['dri:grin:shrug'], 'shots': 'wcw'},
]
GAG = [('sea|dri@.27:happy:point d2@.74:happy:wave>shock:cheer|', 'JUST ONE HOLE...', 'W', 'step knock'), ('storm||', 'OOPS!!!', 'Y', 'whoosh splat crash', ('whirl', 0.5, 1250, 1.2))]
T0 = 2.0
LINE = 'They drilled one hole in this lake. And the whole lake disappeared.'
