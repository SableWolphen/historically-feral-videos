MOOD = 'adventure'
CAST = {'bob': ('dog', {'outfit': 'none', 'fur': '#b87a4a', 'light': '#f8f0e0'}), 'b2': ('dog', {'outfit': 'none', 'fur': '#8a6a4a', 'light': '#d8c8b0'}), 'dad': ('retriever', {'outfit': 'suit', 'oc': '#5a6a4a', 'hat': 'cap'}), 'girl': ('rabbit', {'outfit': 'dress', 'oc': '#c86a8a', 'lashes': True}), 'nur': ('cat', {'outfit': 'apron', 'oc': '#7a9ac8', 'lashes': True})}
MAPS = {3: (-104.5, 41.0, 54.0, [('Indiana', -86.4, 41.0, 0), ('Oregon', -122.8, 45.0, 1)], None)}
ROWS = [
    {'bg': 'sky:day:snow:mountains', 'chars': ['bob:determined:down'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['dad:happy:wave', 'bob:happy:cheer'], 'props': [('car', 800, 1420, 0.6, '#4a6a8a')], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['bob:shock:cheer'], 'shots': 'wcw'},
    {'bg': 'map:america'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['bob:determined:down'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['b2:tired:down'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['nur:sad:cover', 'b2:tired:down'], 'bubble_char': 'nur', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['girl:shock:cover', 'b2:tired:wave'], 'bubble_char': 'girl', 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['dad:shock:cheer', 'b2:laugh:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['bob:happy:wave'], 'shots': 'wcw'},
]
GAG = [('street|bob@.5:shock:cheer>sad:down|', 'LOST!', 'R', 'slap down'), ('snow|b2@.5:determined:down!|snow', '2,500 MILES!', 'Y', 'step step step step')]
T0 = 2.0
LINE = 'This lost dog walked twenty five hundred miles, to get back home.'
