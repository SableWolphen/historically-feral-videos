MOOD = 'adventure'
CAST = {'cap': ('husky', {'outfit': 'uniform', 'oc': '#2a3a5a', 'oc2': '#e8c040', 'hat': 'captain'}), 'cop': ('fox', {'outfit': 'uniform', 'oc': '#2a3a5a', 'oc2': '#e8c040'}), 'wor': ('beaver', {'outfit': 'coat', 'oc': '#e8a03a', 'hat': 'cap'}), 'kid': ('rabbit', {'outfit': 'sweater', 'oc': '#c8504a'}), 'rac': ('raccoon', {'outfit': 'sweater', 'oc': '#c84a4a', 'hat': 'helmet'})}
MAPS = {}
ROWS = [
    {'bg': 'burst:blue', 'chars': ['cap:shock:cover'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'props': [('airliner', 540, 960, 1.05)], 'shots': 'pp'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['wor:worried:hold:paper'], 'shots': 'wcw'},
    {'bg': 'burst:red', 'props': [('gauge', 540, 1420, 1.25)], 'shots': 'pp'},
    {'bg': 'sky:night:sea:moon', 'chars': ['cap:worried:point', 'cop:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['cap:determined:point'], 'bubble_char': 'cap', 'shots': 'wcw'},
    {'bg': 'burst:blue', 'chars': ['cop:happy:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['rac:happy:cheer'], 'props': [('car', 860, 1360, 0.9, '#c84a4a')], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['kid:shock:point'], 'props': [('airliner', 760, 560, 0.5)], 'bubble_char': 'kid', 'shots': 'wcw'},
    {'bg': 'burst:red', 'props': [('smoke', 250, 1250, 1.0), ('airliner', 540, 1200, 1.05, 'slide')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['rac:determined:point'], 'props': [('fire', 800, 1400, 0.6)], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['cap:laugh:cheer', 'cop:laugh:cheer'], 'shots': 'wcxw'},
]
GAG = [('red|cap@.5:shock:cover|', 'NO MORE GAS?!', 'Y', 'snap boom', ('gauge', 0.5, 1920, 0.95, None, {'z': 3})), ('bluex|cop@.5:gag:cheer|', 'WE’RE SO HIGH UP', 'W', 'whoosh')]
T0 = 2.0
LINE = "You're flying a plane. You're eight miles up. And both of your engines just quit."
