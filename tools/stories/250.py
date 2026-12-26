MOOD = 'playful'
CAST = {'jen': ('dog', {'outfit': 'coat', 'oc': '#4a5a8a', 'oc2': '#e8dcc0', 'hat': 'tricorn'}), 'spa': ('fox', {'outfit': 'coat', 'oc': '#a82a34', 'oc2': '#e8c040', 'hat': 'tricorn', 'acc': ('mustache',)}), 'king': ('lion', {'outfit': 'coat', 'oc': '#8a2a34', 'oc2': '#e8c040', 'hat': 'crown'}), 'pol': ('boar', {'outfit': 'coat', 'oc': '#5a4a3a', 'oc2': '#f4f4f4', 'hat': 'wig'}), 'p2': ('goat', {'outfit': 'coat', 'oc': '#3a5a4a', 'oc2': '#f4f4f4', 'hat': 'wig'}), 'was': ('greyhound', {'outfit': 'coat', 'oc': '#2c4a8a', 'oc2': '#e8dcc0', 'hat': 'tricorn'})}
MAPS = {}
ROWS = [
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['jen:angry:point'], 'props': [('earjar', 800, 1330, 0.75)], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['spa:shout:hold:sword', 'jen:shock:down'], 'shots': 'wcxw'},
    {'bg': 'burst:red', 'chars': ['jen:gag:cover'], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['spa:smug:point', 'jen:shock:cover'], 'bubble_char': 'spa', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['pol:tired:shrug', 'jen:angry:fist'], 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['pol:smug:chin', 'p2:smug:chin'], 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['p2:shock:point'], 'props': [('earjar', 800, 1330, 0.75)], 'bubble_char': 'p2', 'shots': 'wcw'},
    {'bg': 'sky:storm:sea', 'props': [('ship', 540, 1240, 1.15), ('fire', 400, 1330, 0.5)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'mood': 'night', 'chars': ['king:tired:shrug'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['was:happy:point'], 'props': [('house', 820, 1330, 0.75)], 'shots': 'wcw'},
]
GAG = [('court||', 'MY EAR!', 'R', 'slap splat', ('earjar', 0.5, 1400, 1.7)), ('storm|jen@.27:angry:point spa@.74:angry:hold:sword|rain', 'THIS MEANS WAR!', 'Y', 'boom crash')]
T0 = 2.0
LINE = "England and Spain once fought a war. And it's named after this guy's ear."
