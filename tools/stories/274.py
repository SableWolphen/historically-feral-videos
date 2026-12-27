MOOD = 'playful'
CAST = {'cole': ('hare', {'outfit': 'suit', 'oc': '#3a6a4a'}), 'art': ('otter', {'outfit': 'apron', 'oc': '#6a86c0'}), 'lady': ('poodle', {'outfit': 'dress', 'oc': '#8a5aac', 'hat': 'bonnet', 'lashes': True}), 'man': ('goat', {'outfit': 'suit', 'oc': '#3a3a4a', 'hat': 'tophat'}), 'shop': ('mouse', {'outfit': 'apron', 'oc': '#d08a4c'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:street:euro', 'chars': ['lady:shock:hold:card', 'man:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['shop:happy:hold:letter'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['cole:tired:hold:letter'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['cole:grin:point', 'art:happy:hold:palette'], 'bubble_char': 'cole', 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['cole:smug:hold:card'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'props': [('bigcard', 540, 1180, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['man:shout:point', 'lady:angry:fist'], 'bubble_char': 'man', 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'mood': 'night', 'chars': ['art:tired:hold:card'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['shop:laugh:cheer', 'lady:happy:hold:card'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['cole:laugh:hold:cash'], 'shots': 'wcw'},
]
GAG = [('street|lady@.5:happy:hold:card>shock:hold:card|', 'AWW, A CARD!', 'Y', 'bell pop'), ('red||', 'IS THAT WINE?!', 'W', 'boom slap', ('bigcard', 0.5, 1200, 1.05))]
T0 = 2.0
LINE = 'The very first Christmas card made people furious. Because of what one little kid was doing on it.'
