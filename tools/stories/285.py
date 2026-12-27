MOOD = 'adventure'
CAST = {'lud': ('jackal', {'outfit': 'sweater', 'oc': '#c87a3a'}), 'gua': ('bulldog', {'outfit': 'uniform', 'oc': '#3a4a6a', 'hat': 'police'}), 'res': ('goat', {'outfit': 'tunic', 'oc': '#5a7a5a', 'hat': 'cap'}), 'bar': ('lion', {'outfit': 'suit', 'oc': '#a83a4a', 'hat': 'tophat'})}
MAPS = {}
ROWS = [
    {'bg': 'room:4a4658:floor:stone', 'chars': ['lud:shock:cover'], 'props': [('bars', 540, 1300, 1.0, None, True)], 'fx': ['red'], 'bubble_char': 'lud', 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['lud:gag:shrug', 'gua:angry:point'], 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'props': [('cell', 540, 1500, 1.35)], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['lud:tired:down'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'props': [('vesuvius', 540, 1330, 1.0)], 'shots': 'pp'},
    {'bg': 'burst:red', 'props': [('bigcloud', 540, 1500, 1.0)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'burst:red', 'props': [('ruins', 540, 1400, 1.0), ('fire', 540, 1500, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:storm:grass:hills', 'mood': 'night', 'props': [('ruins', 540, 1400, 1.0)], 'shots': 'pp'},
    {'bg': 'burst:red', 'chars': ['lud:shock:cover'], 'bubble_char': 'lud', 'shots': 'wcw'},
    {'bg': 'sky:storm:grass:hills', 'chars': ['res:shock:point'], 'props': [('cell', 800, 1370, 0.6)], 'bubble_char': 'res', 'shots': 'wcw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['bar:laugh:cheer', 'lud:smug:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['lud:happy:shrug'], 'shots': 'wcw'},
]
GAG = [('dark|lud@.5:angry:fist|', 'LET ME OUT!', 'W', 'knock knock', ('bars', 0.5, 1700, 1.2, None, {'z': 3})), ('red|lud@.5:shock:cover|flash', 'NEVER MIND!', 'Y', 'boom crash', ('fire', 0.5, 1910, 2.0, None, {'z': 3}))]
T0 = 2.0
LINE = "You're locked in jail. And outside, a volcano just blew up the whole city."
