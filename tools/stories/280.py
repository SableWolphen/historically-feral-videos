MOOD = 'adventure'
CAST = {'king': ('lion', {'outfit': 'tunic', 'oc': '#a83a4a', 'hat': 'crown'}), 'lou': ('boar', {'outfit': 'tunic', 'oc': '#4a6a4a'}), 'con': ('goat', {'outfit': 'tunic', 'oc': '#7a4a8a', 'oc2': '#e8c040'}), 'nob': ('bulldog', {'outfit': 'tunic', 'oc': '#3a5a8a'})}
MAPS = {}
ROWS = [
    {'bg': 'burst:red', 'props': [('pithouse', 540, 1330, 1.0, 'fall')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['king:smile:point'], 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['lou:angry:point', 'con:angry:fist'], 'bubble_char': 'lou', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['nob:happy:wave', 'lou:angry:down', 'con:smug:chin'], 'shots': 'wcxw'},
    {'bg': 'burst:blue', 'props': [('pithouse', 540, 1330, 1.0)], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['nob:worried:shrug'], 'shots': 'wcw'},
    {'bg': 'burst:red', 'chars': ['nob:shock:cheer', 'lou:shock:cheer'], 'fx': ['flash'], 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'props': [('pithouse', 540, 1150, 1.25, 'fall')], 'fx': ['stink'], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['nob:sad:down'], 'fx': ['stink'], 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['king:shock:cover'], 'bubble_char': 'king', 'shots': 'wcw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['con:worried:cover', 'king:worried:cover'], 'shots': 'wcxw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['king:gag:shrug'], 'shots': 'wcw'},
]
GAG = [('red||', 'NOT THE TOILET!', 'Y', 'snap crash splat', ('pithouse', 0.5, 1420, 1.15, 'fall', {'z': 0})), ('court|king@.5:shock:cover|', 'I’M NOT MOVING', 'W', 'boing')]
T0 = 2.0
LINE = "You're the king. You're in a big meeting. And the floor breaks, and everybody falls into the toilet."
