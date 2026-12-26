MOOD = 'serious'
CAST = {'dya': ('husky', {'outfit': 'sweater', 'oc': '#c8504a', 'hat': 'furhat'}), 'h2': ('rabbit', {'outfit': 'sweater', 'oc': '#4a8ab0', 'hat': 'furhat', 'lashes': True}), 'h3': ('fox', {'outfit': 'sweater', 'oc': '#5a8a5a', 'hat': 'furhat'}), 'se': ('bear', {'outfit': 'coat', 'oc': '#5a5a4a', 'oc2': '#8a8a6a', 'hat': 'furhat'}), 'of': ('wolf', {'outfit': 'uniform', 'oc': '#5a6a4a', 'oc2': '#c8303a', 'hat': 'captain'}), 'sc': ('owl', {'outfit': 'suit', 'oc': '#4a5a7a', 'glasses': True})}
MAPS = {}
ROWS = [
    {'bg': 'sky:night:snow:mountains', 'props': [('cuttent', 540, 1300, 1.05)], 'fx': ['snow'], 'shots': 'pp'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['dya:happy:wave', 'h2:happy:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['h2:worried:down', 'h3:worried:down'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['se:shock:point'], 'props': [('cuttent', 760, 1400, 0.7)], 'bubble_char': 'se', 'shots': 'wcw'},
    {'bg': 'sky:night:snow:mountains', 'props': [('footprints', 540, 1150, 1.1)], 'shots': 'pp'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['h3:shock:cover'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['of:neutral:point'], 'bubble_char': 'of', 'shots': 'wcw'},
    {'bg': 'sky:night:snow:mountains', 'props': [('footprints', 540, 1150, 1.1)], 'shots': 'pp'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['sc:neutral:hold:paper'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['dya:happy:wave'], 'shots': 'wcw'},
]
GAG = [('nsnow|h2@.27:sleep:down>shock:cheer h3@.74:sleep:down>shock:cover|', 'GET OUT!', 'R', 'crash boom'), ('nsnow||snow', 'BUT WHY?', 'W', 'slap whoosh', ('cuttent', 0.5, 1300, 1.15))]
T0 = 2.0
LINE = 'Nine hikers cut their way out of their own tent, in the middle of the night. And none of them survived.'
