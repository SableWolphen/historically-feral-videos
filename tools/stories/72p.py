STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 140
CAST = {'brit': ('retriever', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'}),
 'cap': ('wolf', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'eng': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': False, 'trim': '#e0a840'}),
 'sai': ('weasel', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'scarf': 'sweater', 'trim': '#d03a44'})}
MAPS = {1: (-2.0, 57.0, 9.0, [('Peterhead', -1.78, 57.5, 1), ('Edinburgh', -3.19, 55.95, 0), ('Scotland', -4.4, 56.9, 2)], None)}
ROWS = [
    {'bg': 'sub', 'chars': ['cap:shock:cheer'], 'fx': ['flood'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'sub', 'chars': ['eng:smug:point', 'sai:worried:down'], 'shots': 'wcx'},
    {'bg': 'sub', 'chars': ['sai:gag:cover', 'eng:angry:shrug'], 'shots': 'wcx'},
    {'bg': 'deep', 'back': ['subdeep'], 'shots': 'pp'},
    {'bg': 'sub', 'chars': ['cap:angry:point', 'sai:shock:cover'], 'fx': ['flood', 'smoke'], 'shots': 'wcxw'},
    {'bg': 'storm', 'chars': ['brit:determined:point'], 'back': ['subsea'], 'shots': 'wcw'},
    {'bg': 'court', 'chars': ['cap:smug:shrug'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['cap:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
