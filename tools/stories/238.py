MOOD = 'adventure'
CAST = {'mom': ('cat', {'outfit': 'dress', 'oc': '#2a2a34', 'hat': 'bonnet', 'lashes': True}), 'rog': ('cat', {'outfit': 'suit', 'oc': '#3a4a6a'}), 'but': ('boar', {'outfit': 'apron', 'oc': '#d8d0c8'}), 'b2': ('boar', {'outfit': 'suit', 'oc': '#3a3a4a', 'hat': 'tophat'}), 'fam': ('lynx', {'outfit': 'suit', 'oc': '#6a3a4a'}), 'jud': ('walrus', {'outfit': 'coat', 'oc': '#8a2a34', 'oc2': '#f4f4f4', 'hat': 'wig'})}
MAPS = {}
ROWS = [
    {'bg': 'room:c9a27a:floor:window', 'chars': ['but:grin:wave', 'mom:shock:cover'], 'bubble_char': 'but', 'shots': 'wcxw'},
    {'bg': 'sky:storm:sea', 'props': [('ship', 540, 1260, 1.1)], 'fx': ['rain', 'flash'], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['mom:sad:hold:letter'], 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'chars': ['but:smug:hold:letter'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['rog:neutral:down', 'but:grin:shrug'], 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['mom:happy:cheer', 'but:shock:down'], 'bubble_char': 'mom', 'shots': 'wcxw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['fam:shout:cheer', 'b2:smug:hold:cash'], 'bubble_char': 'fam', 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['jud:angry:point', 'b2:worried:down'], 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['but:sad:down'], 'props': [('bars', 540, 1200, 1.0, None, True)], 'shots': 'wcw'},
    {'bg': 'sky:night:grass:trees:moon', 'mood': 'night', 'props': [('grave', 540, 1360, 1.5, {'txt': 'ROGER/TICHBORNE/?'})], 'shots': 'pp'},
]
GAG = [('room|mom@.74:sad:down>shock:cheer but@.27:grin:cheer|', 'HI, MOM!', 'Y', 'knock boing'), ('red|rog@.27:neutral:down but@.74:grin:shrug|', 'SAME GUY?!', 'W', 'boing')]
T0 = 2.0
LINE = "Her rich son was lost at sea. Eleven years later, a butcher in Australia said, hi mom. It's me."
