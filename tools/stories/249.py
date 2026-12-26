MOOD = 'adventure'
CAST = {'f1': ('ferret', {'outfit': 'coat', 'oc': '#4a5a4a', 'oc2': '#e8dcc0', 'hat': 'tophat'}), 'f2': ('weasel', {'outfit': 'coat', 'oc': '#5a4a6a', 'oc2': '#e8dcc0'}), 'gr': ('badger', {'outfit': 'tunic', 'oc': '#6a5a4a', 'hat': 'cap'}), 'pri': ('lion', {'outfit': 'coat', 'oc': '#8a2a34', 'oc2': '#e8c040'}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#34487c', 'oc2': '#e8c040', 'hat': 'shako'}), 'wif': ('cat', {'outfit': 'dress', 'oc': '#8a6a9a', 'lashes': True})}
MAPS = {}
ROWS = [
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'mood': 'night', 'props': [('skull', 540, 1240, 1.25, {'wig': 1})], 'shots': 'pp'},
    {'bg': 'sky:night:grass:trees:moon', 'mood': 'night', 'props': [('grave', 540, 1360, 1.5, {'txt': 'JOSEPH/HAYDN'})], 'shots': 'pp'},
    {'bg': 'sky:night:grass:trees:moon', 'chars': ['f1:smug:hold:cash', 'gr:shock:hold:shovel'], 'bubble_char': 'f1', 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['f1:happy:chin', 'f2:grin:point'], 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['f2:laugh:cheer'], 'props': [('skull', 800, 1330, 0.7)], 'bubble_char': 'f2', 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['pri:shock:cheer'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['cop:angry:point', 'f1:worried:shrug'], 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['wif:smug:cover', 'cop:worried:shrug'], 'bubble_char': 'wif', 'shots': 'wcxw'},
    {'bg': 'sky:night:grass:trees:moon', 'chars': ['f1:grin:hold:gift', 'pri:happy:down'], 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'props': [('skull', 330, 1240, 0.85, {'wig': 1}), ('skull', 760, 1240, 0.85)], 'shots': 'pp'},
]
GAG = [('ntrees|gr@.3:shock:hold:shovel|', 'NO HEAD?!', 'R', 'knock boom', ('grave', 0.74, 1420, 1.15, {'txt': 'HAYDN'})), ('N office|f1@.3:grin:point|', 'WE HAVE IT!', 'Y', 'boing', ('skull', 0.74, 1230, 1.0, {'wig': 1}, {'z': 3}))]
T0 = 2.0
LINE = 'When this famous composer died, somebody stole his head. And it took a hundred and forty five years to get it back.'
