MOOD = 'playful'
CAST = {'pep': ('raccoon', {'outfit': 'suit', 'oc': '#2c4a9a'}), 'kru': ('bear', {'outfit': 'suit', 'oc': '#5a5a5a'}), 'sov': ('wolf', {'outfit': 'uniform', 'oc': '#5a6a4a', 'oc2': '#c8303a', 'hat': 'furhat'}), 'adv': ('owl', {'outfit': 'suit', 'oc': '#3a3a4a', 'glasses': True}), 'nor': ('otter', {'outfit': 'sweater', 'oc': '#4a7ab0', 'hat': 'hardhat'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:sea', 'chars': ['pep:laugh:cheer'], 'props': [('subm', 800, 1200, 0.55)], 'shots': 'wcw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['pep:happy:hold:glass', 'kru:neutral:chin'], 'shots': 'wcxw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['kru:laugh:hold:glass'], 'bubble_char': 'kru', 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['sov:sad:shrug'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['sov:grin:point'], 'props': [('bottle', 820, 1400, 0.9, {'txt': 'VODKA', 'c': '#c8dce8', 'tc': '#3a5a9a'})], 'bubble_char': 'sov', 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['pep:worried:chin', 'sov:worried:chin'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['sov:smug:shrug', 'pep:shock:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['nor:laugh:point'], 'props': [('subm', 800, 1200, 0.55)], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['pep:smug:point', 'adv:shock:down'], 'bubble_char': 'pep', 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['pep:laugh:hold:glass'], 'shots': 'wcw'},
]
GAG = [('hall|kru@.5:laugh:hold:glass|', 'MORE SODA!', 'Y', 'pop boing'), ('sea|pep@.3:shock:cheer|', 'A SUBMARINE?!', 'R', 'bell boom', ('subm', 0.74, 1330, 0.8))]
T0 = 2.0
LINE = 'This soda company once got paid in submarines. Seventeen of them.'
