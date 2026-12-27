MOOD = 'playful'
CAST = {'ric': ('sheep', {'outfit': 'sweater', 'oc': '#5a7a5a', 'hat': 'cap'}), 'gov': ('owl', {'outfit': 'suit', 'oc': '#4a4a6a', 'glasses': True}), 'rid': ('dog', {'outfit': 'coat', 'oc': '#7a5a3a', 'hat': 'fieldhat'}), 'sci': ('raccoon', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True})}
MAPS = {}
ROWS = [
    {'bg': 'burst:red', 'props': [('pants', 540, 1560, 1.3, 'fire')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['ric:shock:cover'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['ric:worried:point'], 'props': [('flower', 800, 1330, 1.0), ('flower', 930, 1360, 0.8)], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['gov:happy:point', 'ric:happy:chin'], 'bubble_char': 'gov', 'shots': 'wcxw'},
    {'bg': 'sky:day:grass:trees', 'chars': ['ric:smile:hold:bucket'], 'shots': 'wcw'},
    {'bg': 'burst:blue', 'props': [('pants', 540, 1560, 1.3)], 'shots': 'pp'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['rid:shock:cover'], 'props': [('smoke', 540, 1400, 1.0)], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'props': [('pants', 540, 1500, 1.15, 'fire')], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['ric:sad:down'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['ric:happy:cheer', 'gov:worried:shrug'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['sci:laugh:cheer'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['ric:gag:shrug'], 'props': [('pants', 850, 1330, 0.6)], 'shots': 'wcw'},
]
GAG = [('room|ric@.32:smile:down|', 'LAUNDRY DAY', 'W', 'step', ('pants', 0.72, 1500, 0.9, None, {'z': 0})), ('red|ric@.32:shock:cheer|flash', 'MY PANTS!', 'Y', 'boom crash', ('pants', 0.72, 1560, 1.0, 'fire', {'z': 0}))]
T0 = 2.0
LINE = 'Your pants are drying by the fire. And then your pants blow up.'
