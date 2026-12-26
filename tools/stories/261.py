MOOD = 'playful'
CAST = {'den': ('mouse', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True}), 'pre': ('lion', {'outfit': 'suit', 'oc': '#3a4a6a'}), 'gen': ('bulldog', {'outfit': 'uniform', 'oc': '#5a6a3a', 'oc2': '#e8c040', 'hat': 'captain'}), 'sol': ('raccoon', {'outfit': 'uniform', 'oc': '#6a7a4a', 'oc2': '#a8b07a', 'hat': 'brodie'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:night:grass:trees:moon', 'props': [('bats', 540, 1000, 1.1, {'n': 9})], 'shots': 'pp'},
    {'bg': 'sky:day:sand:hills', 'chars': ['den:happy:point'], 'props': [('bats', 800, 900, 0.6, {'n': 5})], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['den:shock:point'], 'bubble_char': 'den', 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['pre:smug:hold:letter'], 'shots': 'wcw'},
    {'bg': 'burst:blue', 'props': [('bats', 540, 1050, 1.1, {'n': 12})], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['gen:happy:point', 'den:happy:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['sol:worried:shrug'], 'bubble_char': 'sol', 'shots': 'wcw'},
    {'bg': 'burst:red', 'props': [('fire', 540, 1500, 1.6), ('bats', 540, 900, 0.9, {'n': 6})], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['gen:shock:hold:paper', 'den:smug:shrug'], 'shots': 'wcxw'},
    {'bg': 'sky:night:sea:moon', 'chars': ['den:sad:wave'], 'props': [('bats', 800, 900, 0.6, {'n': 5})], 'shots': 'wcw'},
]
GAG = [('ntrees|den@.5:shock:point|', 'BATS!', 'Y', 'whoosh whoosh', ('bats', 0.5, 820, 1.15, {'n': 9}, {'z': 1})), ('red|gen@.5:shock:cheer|flash', 'OUR OWN BASE?!', 'W', 'boom crash', ('fire', 0.5, 1910, 2.0, None, {'z': 3}))]
T0 = 2.0
LINE = 'America once spent two million dollars, on a bomb full of live bats.'
