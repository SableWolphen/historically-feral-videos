MOOD = 'playful'
CAST = {'dr': ('husky', {'outfit': 'sweater', 'oc': '#4a7ab0', 'hat': 'cap'}), 'd2': ('moose', {'outfit': 'sweater', 'oc': '#c8a04a'}), 'gov': ('goat', {'outfit': 'suit', 'oc': '#3a4a6a', 'glasses': True}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#34487c', 'oc2': '#e8c040', 'hat': 'police'}), 'wo': ('beaver', {'outfit': 'tunic', 'oc': '#d88a3a', 'hat': 'hardhat'}), 'si': ('fox', {'outfit': 'tunic', 'oc': '#8a4a9a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:street:modern', 'chars': ['dr:shock:cheer'], 'props': [('car', 810, 1350, 0.8, '#c84a4a')], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['dr:worried:shrug'], 'props': [('car', 810, 1350, 0.8, '#4a7ab0')], 'shots': 'wcw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['d2:angry:fist', 'dr:angry:point'], 'shots': 'wcxw'},
    {'bg': 'room:c9b8a0:floor:columns', 'chars': ['gov:smug:point'], 'bubble_char': 'gov', 'shots': 'wcw'},
    {'bg': 'burst:gold', 'props': [('sign', 540, 1100, 1.2, {'txt': 'H-DAY'})], 'shots': 'pp'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['si:laugh:hold:mic'], 'shots': 'wcw'},
    {'bg': 'sky:night:street:modern:moon', 'chars': ['wo:determined:point'], 'props': [('sign', 810, 1200, 0.55, {'txt': 'RIGHT'})], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'mood': 'night', 'chars': ['cop:shout:cheer'], 'bubble_char': 'cop', 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['cop:shout:point', 'd2:shock:cover'], 'bubble_char': 'cop', 'shots': 'wcxw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['dr:laugh:wave'], 'props': [('car', 810, 1350, 0.8, '#4a7ab0')], 'shots': 'wcw'},
]
GAG = [('city|dr@.32:shock:cheer|', 'WRONG SIDE!', 'R', 'crash bell', ('car', 1.4, 1450, 1.0, '#c84a4a', {'x': 0.72, 'd': 0.9, 'z': 3})), ('street|cop@.5:shout:point|', 'SWITCH! NOW!', 'Y', 'slap whoosh')]
T0 = 2.0
LINE = 'One morning, every driver in Sweden had to switch to the other side of the road. At the exact same time.'
