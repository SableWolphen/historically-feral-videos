MOOD = 'adventure'
CAST = {'bet': ('cat', {'outfit': 'uniform', 'oc': '#a83a4a', 'oc2': '#e8c040', 'lashes': True}), 'pil': ('dog', {'outfit': 'uniform', 'oc': '#5a6a3a', 'oc2': '#e8c040', 'hat': 'captain'}), 'nur': ('sheep', {'outfit': 'apron', 'oc': '#7a9ac8', 'lashes': True}), 'res': ('bulldog', {'outfit': 'coat', 'oc': '#c8a03a', 'hat': 'helmet'})}
MAPS = {}
ROWS = [
    {'bg': 'burst:red', 'props': [('lift', 540, 1450, 1.1, 'snap')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:day:street:modern', 'chars': ['bet:happy:wave'], 'shots': 'wcw'},
    {'bg': 'sky:storm:street:modern', 'chars': ['pil:worried:chin'], 'props': [('airliner', 760, 560, 0.55, 'army')], 'shots': 'wcw'},
    {'bg': 'burst:red', 'props': [('blast', 540, 1250, 1.4)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['bet:shock:cover'], 'fx': ['red'], 'shots': 'wcw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['nur:worried:point', 'bet:tired:down'], 'bubble_char': 'nur', 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'props': [('lift', 540, 1500, 1.1)], 'shots': 'pp'},
    {'bg': 'burst:red', 'props': [('lift', 540, 1250, 1.0, 'snap')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'burst:blue', 'chars': ['res:shock:cover'], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['res:shock:point', 'bet:tired:wave'], 'bubble_char': 'res', 'shots': 'wcxw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['bet:happy:cheer'], 'props': [('house', 800, 1330, 0.75)], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['bet:smug:shrug'], 'shots': 'wcw'},
]
GAG = [('red||', 'NOT LIKE THIS!', 'Y', 'snap whoosh crash', ('lift', 0.5, 1450, 1.2, 'snap', {'z': 0})), ('dark|bet@.5:shock:cheer|', '75 FLOORS?!', 'W', 'whoosh')]
T0 = 2.0
LINE = "You're in an elevator. You're seventy-five floors up. And the cables just broke."
