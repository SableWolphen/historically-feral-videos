STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'cha': ('lynx', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'crown', 'scarf': 'robe', 'trim': '#f0b43c'}),
 'kn': ('bear', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'scarf': 'armor', 'trim': '#d03a44'}),
 'kn2': ('wolf', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'armor', 'trim': '#d03a44'}),
 'pop': ('goat', {'coat': '#f0dcb8', 'coatdk': '#96648a', 'scarf': 'tunic', 'trim': '#c8343c'}),
 'que': ('cat', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': 'robe', 'trim': '#f0c040'}),
 'sch': ('badger', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'tunic', 'trim': '#d03a44'}),
 'sch2': ('weasel', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'tunic', 'trim': '#fff0d8'})}
ROWS = [
    {'bg': 'throne', 'chars': ['cha:shock:cover'], 'fx': ['shards'], 'shots': 'wcw'},
    {'bg': 'throne', 'chars': ['cha:happy:cheer'], 'shots': 'wcw'},
    {'bg': 'sunny', 'chars': ['kn:shock:cover', 'cha:angry:point'], 'shots': 'wcx'},
    {'bg': 'sunny', 'chars': ['cha:angry:fist', 'kn2:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'throne', 'chars': ['cha:worried:shrug', 'que:sad:down'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['cha:worried:cover'], 'fx': ['shards'], 'shots': 'wcw'},
    {'bg': 'school', 'chars': ['sch:shock:cover', 'sch2:worried:cover'], 'fx': ['shards'], 'shots': 'wcx'},
    {'bg': 'hall', 'chars': ['sch:determined:point'], 'fx': ['shards'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['cha:sad:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
