MOOD = 'playful'
CAST = {'t1': ('raccoon', {'outfit': 'sweater', 'oc': '#3a3a44', 'hat': 'cap'}), 't2': ('fox', {'outfit': 'sweater', 'oc': '#4a4a3a', 'hat': 'bandana'}), 'ins': ('beaver', {'outfit': 'coat', 'oc': '#c8504a', 'oc2': '#e8dcc0', 'hat': 'cap'}), 'cop': ('moose', {'outfit': 'uniform', 'oc': '#a82a34', 'oc2': '#e8c040', 'hat': 'fieldhat'}), 'ch': ('bear', {'outfit': 'sweater', 'oc': '#5a8a5a', 'hat': 'chef'})}
MAPS = {}
ROWS = [
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['t1:grin:point', 't2:laugh:cheer'], 'props': [('barrel2', 540, 1460, 0.6, None, True)], 'shots': 'wcxw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['ch:happy:cheer'], 'props': [('barrel2', 820, 1330, 0.62)], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'props': [('barrel2', 250, 1300, 0.7), ('barrel2', 540, 1330, 0.7), ('barrel2', 830, 1300, 0.7)], 'shots': 'pp'},
    {'bg': 'sky:night:street:euro:moon', 'chars': ['t1:smug:point', 't2:grin:chin'], 'bubble_char': 't1', 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['t2:smug:hold:pail'], 'props': [('barrel2', 820, 1330, 0.62)], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['t1:tired:shrug'], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['ins:shock:cheer'], 'props': [('barrel2', 820, 1360, 0.62, {'rot': 0.5})], 'bubble_char': 'ins', 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['ins:shock:cover'], 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['cop:angry:point', 't1:sad:down'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['ch:laugh:cheer'], 'shots': 'wcw'},
]
GAG = [('N dark|t1@.5:grin:point|', 'GET THE GOLD!', 'Y', 'step step', ('barrel2', 0.5, 1640, 0.8, None, {'z': 3})), ('snow|ch@.5:shock:cover|', 'NOT THE SYRUP!', 'R', 'boing splat')]
T0 = 2.0
LINE = 'These thieves stole more than eighteen million dollars. Of maple syrup.'
