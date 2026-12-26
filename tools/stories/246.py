MOOD = 'playful'
CAST = {'nas': ('owl', {'outfit': 'tunic', 'oc': '#e8ecf4', 'glasses': True}), 'n2': ('raccoon', {'outfit': 'suit', 'oc': '#4a6aa0'}), 'far': ('sheep', {'outfit': 'tunic', 'oc': '#c86a4a', 'hat': 'fieldhat'}), 'kid': ('hamster', {'outfit': 'tunic', 'oc': '#4a9a6a', 'hat': 'cap'}), 'ran': ('dog', {'outfit': 'uniform', 'oc': '#8a7a4a', 'oc2': '#c8b060', 'hat': 'fieldhat'}), 'dj': ('fox', {'outfit': 'tunic', 'oc': '#7a4a9a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sand:hills', 'chars': ['ran:smug:hold:paper'], 'bubble_char': 'ran', 'shots': 'wcw'},
    {'bg': 'sky:night:sea:moon', 'props': [('station', 540, 1100, 1.1)], 'shots': 'pp'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['nas:worried:shrug', 'n2:shock:cover'], 'bubble_char': 'nas', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['kid:laugh:cheer'], 'shots': 'wcw'},
    {'bg': 'sky:night:sea:moon', 'props': [('station', 540, 1000, 1.0, {'fire': 1, 'rot': -0.5})], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:day:sand:hills', 'mood': 'night', 'chars': ['far:shock:cover'], 'bubble_char': 'far', 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['far:shock:point'], 'props': [('station', 800, 1380, 0.55)], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['kid:laugh:hold:cash'], 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['ran:smug:point', 'nas:shock:down'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['dj:laugh:hold:mic'], 'shots': 'wcw'},
]
GAG = [('nsea||', 'LOOK OUT!', 'R', 'whoosh boom', ('station', 0.8, 500, 0.8, {'fire': 1, 'rot': -0.6}, {'x': 0.3, 'y': 1300, 's': 1.2, 'd': 1.8})), ('desert|ran@.5:smug:hold:paper|', '$400 FINE!', 'Y', 'slap bell')]
T0 = 2.0
LINE = 'America dropped a space station on Australia. So Australia wrote them a ticket. For littering.'
