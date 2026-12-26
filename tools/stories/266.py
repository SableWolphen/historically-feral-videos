MOOD = 'adventure'
CAST = {'eng': ('beaver', {'outfit': 'suit', 'oc': '#5a4a3a', 'hat': 'tophat'}), 'wo': ('dog', {'outfit': 'tunic', 'oc': '#7a5a4a', 'hat': 'cap'}), 'w2': ('raccoon', {'outfit': 'tunic', 'oc': '#4a6a5a', 'hat': 'cap'}), 'lad': ('rabbit', {'outfit': 'dress', 'oc': '#c87ab0', 'hat': 'bonnet', 'lashes': True}), 'gu': ('fox', {'outfit': 'suit', 'oc': '#4a5a7a', 'hat': 'tophat'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:grass:hills', 'props': [('lifthouse', 540, 1430, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['lad:gag:cover'], 'fx': ['stink'], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'mood': 'night', 'chars': ['gu:sad:cover'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['eng:smug:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'props': [('jacks', 540, 1250, 1.1)], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['eng:shout:cheer', 'wo:determined:fist', 'w2:determined:fist'], 'bubble_char': 'eng', 'shots': 'wcxw'},
    {'bg': 'sky:day:grass:hills', 'props': [('lifthouse', 540, 1430, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:day:street:euro', 'chars': ['gu:worried:chin'], 'bubble_char': 'gu', 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['lad:shock:point'], 'props': [('house', 810, 1330, 0.75)], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['eng:smug:cheer'], 'shots': 'wcw'},
]
GAG = [('field||', 'GOING UP!', 'Y', 'bell knock', ('lifthouse', 0.5, 1480, 1.05)), ('street|gu@.5:shock:cheer|', 'WE ARE MOVING?!', 'R', 'boing')]
T0 = 2.0
LINE = 'A city once lifted up its own buildings. Hotels, stores, everything. With the people still inside.'
