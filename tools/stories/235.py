MOOD = 'adventure'
CAST = {'nel': ('fox', {'outfit': 'coat', 'oc': '#5a7a5a', 'oc2': '#e8dcc0', 'hat': 'cap', 'lashes': True}), 'bos': ('boar', {'outfit': 'suit', 'oc': '#5a4a4a', 'acc': ('mustache',)}), 'ver': ('goat', {'outfit': 'suit', 'oc': '#3a4a6a'}), 'mon': ('baboon', {'outfit': 'none'}), 'man': ('crane', {'outfit': 'suit', 'oc': '#6a3a3a'}), 'liz': ('cat', {'outfit': 'dress', 'oc': '#8a4a6a', 'hat': 'bonnet', 'lashes': True})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'chars': ['nel:determined:wave'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['nel:smug:hold:newspaper'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['bos:angry:point', 'nel:angry:down'], 'bubble_char': 'bos', 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['nel:determined:fist'], 'bubble_char': 'nel', 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['nel:happy:wave'], 'props': [('ship', 820, 1130, 0.5)], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['ver:happy:point', 'mon:grin:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:asia', 'chars': ['man:smug:point', 'nel:shock:down'], 'bubble_char': 'man', 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['liz:smug:wave'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'props': [('train', 540, 1290, 1.1)], 'shots': 'pp'},
    {'bg': 'burst:gold', 'chars': ['nel:laugh:cheer', 'mon:grin:cheer'], 'shots': 'wcxw'},
]
GAG = [('sky:day:grass:hills|nel@.5:determined:point!|', '72 DAYS!', 'Y', 'bell step step', ('train', -0.5, 1150, 0.8, None, {'x': 1.6, 'd': 2.0, 'z': 0})), ('red|liz@.72:smug:wave nel@.27:shock:cheer|', 'A RACE?!', 'W', 'boing')]
T0 = 2.0
LINE = 'This woman raced around the whole world by herself. And halfway there, she found out somebody was racing her.'
