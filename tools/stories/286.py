MOOD = 'serious'
CAST = {'min': ('fox', {'outfit': 'dress', 'oc': '#5a4a7a', 'lashes': True}), 'k1': ('rabbit', {'outfit': 'sweater', 'oc': '#c8504a'}), 'k2': ('mouse', {'outfit': 'coat', 'oc': '#4a7a8a'}), 'k3': ('squirrel', {'outfit': 'sweater', 'oc': '#c8a03a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:night:snow:mountains', 'chars': ['min:shock:cover'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['min:smile:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['k1:happy:wave', 'k2:happy:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:storm:grass:hills', 'props': [('bigcloud', 540, 1500, 1.0, 'snow')], 'fx': ['snow'], 'shots': 'pp'},
    {'bg': 'sky:night:snow:mountains', 'props': [('cabin', 540, 1400, 1.0)], 'fx': ['snow'], 'shots': 'pp'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['k1:shock:cover', 'k2:shock:cover', 'k3:worried:cover'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['min:determined:point'], 'fx': ['snow'], 'bubble_char': 'min', 'shots': 'wcw'},
    {'bg': 'sky:storm:grass:hills', 'chars': ['k3:worried:down', 'k2:worried:down'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['min:determined:down', 'k1:worried:down'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'sky:night:snow:mountains', 'props': [('cabin', 540, 1400, 1.2)], 'fx': ['snow'], 'shots': 'pp'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['min:sad:down'], 'props': [('grave', 800, 1350, 0.7)], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['min:happy:cheer', 'k1:laugh:cheer', 'k2:laugh:cheer'], 'shots': 'wcxw'},
]
GAG = [('room|min@.5:happy:point|', 'GOOD MORNING, CLASS', 'W', 'bell'), ('nsnow|min@.5:shock:cover|snow flash', 'WHERE’S THE ROOF?!', 'Y', 'whoosh crash')]
T0 = 2.0
LINE = "You're the teacher. There's a blizzard outside. And the wind just ripped the roof off your school."
