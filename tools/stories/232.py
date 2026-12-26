MOOD = 'adventure'
CAST = {'jim': ('hamster', {'outfit': 'tunic', 'oc': '#c8784a', 'hat': 'cap'}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#34487c', 'oc2': '#e8c040', 'hat': 'police'}), 'fbi': ('raccoon', {'outfit': 'suit', 'oc': '#2c2c3a'}), 'f2': ('owl', {'outfit': 'suit', 'oc': '#4a4a3a', 'glasses': True}), 'hay': ('wolf', {'outfit': 'coat', 'oc': '#5a4a4a', 'hat': 'cap'}), 'art': ('goat', {'outfit': 'apron', 'oc': '#7a8a9a', 'hat': 'cap', 'glasses': True})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:street:euro', 'props': [('nickel', 540, 1050, 1.35, {'open': 1, 'at': 0.7})], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['jim:happy:hold:newspaper'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['jim:shock:hold:coin'], 'bubble_char': 'jim', 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['cop:worried:point', 'fbi:shock:chin'], 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['f2:tired:hold:paper'], 'shots': 'wcw'},
    {'bg': 'sky:night:street:euro:moon', 'chars': ['hay:worried:shrug'], 'bubble_char': 'hay', 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['hay:gag:cover'], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['f2:shock:cheer', 'fbi:tired:shrug'], 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window', 'chars': ['art:worried:hold:palette'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'mood': 'night', 'chars': ['art:sad:down', 'fbi:determined:point'], 'shots': 'wcxw'},
]
GAG = [('street||', 'CLINK!', 'Y', 'bell pop', ('nickel', 0.5, 500, 1.2, None, {'y': 1150, 'd': 0.7, 't': 0.1})), ('red||', 'A SPY CODE?!', 'W', 'boing boom', ('nickel', 0.5, 1080, 1.5, {'open': 1, 'at': 2.2}))]
T0 = 2.0
LINE = 'A paperboy dropped a nickel. It popped open. And there was a secret code inside.'
