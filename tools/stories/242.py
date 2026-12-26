MOOD = 'serious'
CAST = {'car': ('jackal', {'outfit': 'suit', 'oc': '#c8a870', 'hat': 'fieldhat', 'acc': ('mustache',)}), 'lor': ('greyhound', {'outfit': 'suit', 'oc': '#5a6a4a', 'hat': 'cap'}), 'rep': ('raccoon', {'outfit': 'suit', 'oc': '#4a4a5a', 'hat': 'cap'}), 'doy': ('walrus', {'outfit': 'suit', 'oc': '#5a4a3a', 'acc': ('mustache',)}), 'doc': ('owl', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True})}
MAPS = {}
ROWS = [
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['car:shock:hold:lamp'], 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['car:shock:point'], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['car:happy:hold:lamp'], 'props': [('chest', 800, 1360, 0.95)], 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['lor:happy:wave'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['rep:shout:hold:newspaper', 'doy:worried:chin'], 'bubble_char': 'rep', 'shots': 'wcxw'},
    {'bg': 'burst:blue', 'props': [('mosquito', 540, 1150, 1.6)], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['car:neutral:shrug'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['doc:neutral:hold:paper'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['car:smug:wave'], 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['rep:grin:hold:cash'], 'shots': 'wcw'},
]
GAG = [('N dark|car@.5:determined:hold:lamp>shock:hold:lamp|', "DON'T OPEN IT!", 'R', 'knock boom'), ('N dark||', 'THE CURSE...', 'Y', 'boom down', ('coffin', 0.5, 1330, 1.5, {'c': '#e0b040', 'txt': 'TUT'}))]
T0 = 2.0
LINE = "They opened King Tut's tomb. And then, people started dying."
