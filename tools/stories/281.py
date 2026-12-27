MOOD = 'adventure'
CAST = {'cru': ('fox', {'outfit': 'suit', 'oc': '#5a3a4a', 'hat': 'tophat'}), 'eng': ('beaver', {'outfit': 'apron', 'oc': '#4a6a8a', 'hat': 'cap'}), 'fan': ('dog', {'outfit': 'coat', 'oc': '#8a6a3a', 'hat': 'cap'}), 'pho': ('raccoon', {'outfit': 'suit', 'oc': '#6a6a4a', 'hat': 'cap'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sand:hills', 'props': [('twotrains', 540, 1350, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:day:grass:hills', 'chars': ['cru:grin:point'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['cru:happy:cheer', 'eng:worried:chin'], 'bubble_char': 'cru', 'shots': 'wcxw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['cru:smug:point'], 'props': [('tent', 800, 1350, 0.6)], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['fan:laugh:cheer', 'pho:happy:wave'], 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['eng:shock:point'], 'bubble_char': 'eng', 'shots': 'wcw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'props': [('twotrains', 540, 1350, 1.15)], 'shots': 'pp'},
    {'bg': 'burst:red', 'props': [('twotrains', 540, 1450, 1.1, 'boom')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'burst:red', 'chars': ['fan:shock:cover', 'pho:shock:cheer'], 'bubble_char': 'fan', 'shots': 'wcxw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['fan:grin:cheer'], 'props': [('smoke', 800, 1300, 1.0)], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['cru:sad:hold:newspaper'], 'bubble_char': 'cru', 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['cru:smug:shrug'], 'shots': 'wcw'},
]
GAG = [('desert|cru@.5:grin:cheer|', 'WATCH THIS!', 'W', 'whoosh whoosh', ('twotrains', 0.5, 1900, 0.8, None, {'z': 3})), ('red|cru@.5:shock:cover|flash', 'TOO CLOSE!', 'Y', 'boom crash', ('twotrains', 0.5, 1900, 0.9, 'boom', {'z': 3}))]
T0 = 2.0
LINE = "You're watching two trains race straight at each other. On purpose. And you're standing too close."
