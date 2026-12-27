MOOD = 'playful'
CAST = {'ann': ('rabbit', {'outfit': 'dress', 'oc': '#c86a8a', 'lashes': True}), 'hub': ('dog', {'outfit': 'sweater', 'oc': '#4a6a8a', 'hat': 'cap'}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#3a4a6a', 'hat': 'police'}), 'af': ('husky', {'outfit': 'uniform', 'oc': '#5a6a8a', 'oc2': '#e8c040', 'hat': 'captain'}), 'lady': ('poodle', {'outfit': 'coat', 'oc': '#7a5a8a', 'lashes': True, 'glasses': True}), 'far': ('goat', {'outfit': 'sweater', 'oc': '#8a6a3a', 'hat': 'cap'})}
MAPS = {}
ROWS = [
    {'bg': 'burst:red', 'props': [('meteor', 500, 1250, 1.25)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['ann:sleep:down'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'props': [('radio', 760, 1360, 1.0), ('meteor', 380, 1130, 0.7)], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'burst:gold', 'chars': ['ann:shock:cover'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['far:shock:point', 'cop:worried:chin'], 'bubble_char': 'far', 'shots': 'wcxw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['af:determined:point'], 'props': [('meteor', 800, 1300, 0.45)], 'shots': 'wcw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['hub:shock:shrug'], 'props': [('house', 800, 1330, 0.75)], 'bubble_char': 'hub', 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['lady:angry:point', 'ann:gag:cover'], 'bubble_char': 'lady', 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['ann:tired:hold:cash', 'lady:smug:chin'], 'shots': 'wcxw'},
    {'bg': 'room:c9a27a:floor:window', 'props': [('door', 620, 1330, 1.0), ('meteor', 360, 1340, 0.42)], 'shots': 'pp'},
    {'bg': 'sky:day:grass:hills', 'chars': ['far:laugh:hold:cash'], 'props': [('car', 810, 1350, 0.75, '#c84a4a')], 'shots': 'wcw'},
    {'bg': 'sky:night:street:euro:moon', 'chars': ['ann:gag:shrug'], 'shots': 'wcw'},
]
GAG = [('room|ann@.5:sleep:down|', 'ZZZZ...', 'W', 'whoosh', ('meteor', 1.2, -100, 0.8, None, {'x': 0.62, 'd': 0.9, 'z': 3})), ('red|ann@.5:shock:cheer|flash', 'A SPACE ROCK?!', 'Y', 'boom crash', ('meteor', 0.5, 1860, 1.0, None, {'z': 3}))]
T0 = 2.0
LINE = "You're asleep on your couch. And a rock from space comes through the roof, and lands on you."
