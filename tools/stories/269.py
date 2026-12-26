MOOD = 'adventure'
CAST = {'ros': ('fox', {'outfit': 'suit', 'oc': '#4a7ab0', 'acc': ('mustache',)}), 't1': ('rabbit', {'outfit': 'dress', 'oc': '#e88a4a', 'lashes': True}), 't2': ('dog', {'outfit': 'tunic', 'oc': '#4aa08a', 'hat': 'bandana'}), 'ita': ('bulldog', {'outfit': 'uniform', 'oc': '#3a4a3a', 'oc2': '#c8303a', 'hat': 'captain'}), 'cop': ('wolf', {'outfit': 'uniform', 'oc': '#34487c', 'oc2': '#e8c040', 'hat': 'police'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'props': [('fort', 540, 1280, 1.0, {'txt': 'ROSE ISLAND', 'flag': ('#f08a3a', '#f8f4ea', '#f08a3a')})], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['ros:angry:fist'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['ros:smug:point'], 'props': [('fort', 820, 1200, 0.42, {'leg': '#8a94a4', 'flag': ('#f08a3a', '#f8f4ea', '#f08a3a')})], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['t1:happy:hold:glass', 't2:laugh:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['ros:determined:cheer'], 'bubble_char': 'ros', 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['ita:shout:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['cop:determined:point', 't2:shock:cheer'], 'shots': 'wcxw'},
    {'bg': 'burst:red', 'props': [('fort', 540, 1280, 1.0, {'leg': '#8a94a4', 'flag': ('#f08a3a', '#f8f4ea', '#f08a3a')}), ('fire', 540, 1500, 0.8)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:storm:sea', 'props': [('fort', 540, 1380, 1.0, {'leg': '#8a94a4', 'flag': ('#f08a3a', '#f8f4ea', '#f08a3a')}), ('water', 540, 1920, 1.0, {'v': 60, 'max': 500}, True)], 'fx': ['rain', 'flash'], 'shots': 'pp'},
    {'bg': 'burst:gold', 'chars': ['ros:shock:hold:paper'], 'shots': 'wcw'},
]
GAG = [('sea||', 'MY OWN COUNTRY!', 'Y', 'bell', ('fort', 0.5, 1300, 1.05, {'leg': '#8a94a4', 'txt': 'ROSE ISLAND', 'flag': ('#f08a3a', '#f8f4ea', '#f08a3a')})), ('red|ros@.5:shock:cheer|flash', 'KABOOM!', 'W', 'boom crash', ('fire', 0.5, 1910, 2.0, None, {'z': 3}))]
T0 = 2.0
LINE = 'This man built his own country, out in the ocean. So Italy blew it up.'
