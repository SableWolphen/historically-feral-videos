MOOD = 'playful'
CAST = {'ju': ('fox', {'outfit': 'suit', 'oc': '#6a5a3a', 'glasses': True}),
 'br': ('bulldog', {'outfit': 'suit', 'oc': '#3a4a6a', 'hat': 'tophat'}), 'ge': ('badger', {'outfit': 'military', 'oc': '#6a7268', 'hat': 'captain'}), 'g2': ('goat', {'outfit': 'military', 'oc': '#6a7268', 'hat': 'helmet'}),
 's1': ('ferret', {'outfit': 'coat', 'oc': '#4a4a5a', 'hat': 'fieldhat'}), 's2': ('raccoon', {'outfit': 'coat', 'oc': '#5a4a3a', 'hat': 'tophat'}), 's3': ('mouse', {'outfit': 'coat', 'oc': '#3a5a4a', 'hat': 'cap'}),
 'sc': ('sheep', {'outfit': 'sweater', 'oc': '#4a7a5a', 'hat': 'cap'}), 'wi': ('cat', {'outfit': 'dress', 'oc': '#2a2430', 'lashes': True, 'hat': 'bonnet'})}
MAPS = {}
OFFICE = 'room:a8987a:floor:window,shelf'
ROWS = [
    {'bg': 'burst:red', 'chars': ['ju:grin:hold:letter'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['ju:determined:down'], 'props': [('hen', 945, 1390, 1.0, 'flip', True), ('hen', 150, 1390, 1.0, None, True)], 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['br:smug:shrug', 'ju:sad:down'], 'bubble_char': 'br', 'shots': 'wcxw'},
    {'bg': OFFICE, 'chars': ['ge:happy:point', 'ju:grin:down'], 'bubble_char': 'ge', 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['ju:smug:hold:book'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['sc:shock:hold:wine'], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['s1:smug:chin', 's2:grin:wave'], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['br:happy:point', 'ju:smug:chin'], 'bubble_char': 'br', 'shots': 'wcxw'},
    {'bg': 'sky:day:grass:trees', 'chars': ['wi:grin:hold:cash'], 'props': [('grave', 850, 1400, 1.7)], 'shots': 'wcw'},
    {'bg': OFFICE, 'mood': 'night', 'chars': ['ju:smug:whisper', 'ge:shock:chin'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:sand:sun', 'chars': ['g2:tired:down', 'ge:worried:shrug'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['ju:laugh:cheer'], 'props': [('medal', 170, 1010, 1.7, None, True), ('medal', 910, 1010, 1.7, None, True)], 'shots': 'wcw'},
    {'bg': OFFICE, 'chars': ['ju:happy:wave'], 'shots': 'wcw'},
]
