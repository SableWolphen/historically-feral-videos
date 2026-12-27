MOOD = 'adventure'
CAST = {'geo': ('retriever', {'outfit': 'coat', 'oc': '#2c4a8a', 'oc2': '#e8dcc0', 'hat': 'tricorn'}), 'rac': ('raccoon', {'outfit': 'coat', 'oc': '#6a5a4a', 'oc2': '#c8b89a', 'hat': 'tricorn'}), 'bea': ('bear', {'outfit': 'coat', 'oc': '#5a6a4a', 'oc2': '#c8b89a', 'hat': 'cap'}), 'ral': ('boar', {'outfit': 'coat', 'oc': '#34487c', 'oc2': '#c8303a', 'hat': 'shako'}), 'h2': ('wolf', {'outfit': 'coat', 'oc': '#34487c', 'oc2': '#c8303a', 'hat': 'shako'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:night:snow:mountains', 'chars': ['geo:determined:point'], 'props': [('floes', 540, 1560, 1.3, None, True)], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['rac:tired:down', 'bea:sad:down'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'sky:night:snow:mountains', 'mood': 'night', 'chars': ['geo:worried:chin'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['ral:smug:hold:mug'], 'bubble_char': 'ral', 'shots': 'wcw'},
    {'bg': 'sky:night:snow:mountains', 'props': [('durham', 540, 1330, 1.1), ('floes', 540, 1520, 1.3)], 'fx': ['snow'], 'shots': 'pp'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['geo:determined:fist', 'bea:tired:down'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['geo:shout:hold:sword', 'ral:shock:cheer'], 'fx': ['snow', 'flash'], 'shots': 'wcxw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['rac:laugh:cheer', 'h2:shock:cheer'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['h2:angry:shrug'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['geo:happy:hold:sword'], 'shots': 'wcw'},
]
GAG = [('nsnow|geo@.5:determined:point|snow', 'ROW! ROW!', 'Y', 'whoosh crash', ('floes', 0.5, 1640, 1.4, None, {'z': 3})), ('snow|geo@.27:shout:hold:sword ral@.74:tired:down>shock:cheer|snow', 'SURPRISE!', 'R', 'boom boom')]
T0 = 2.0
LINE = 'On Christmas night, George Washington took his freezing army across a river full of ice. To launch a surprise attack.'
