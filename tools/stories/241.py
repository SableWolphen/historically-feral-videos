MOOD = 'serious'
CAST = {'h1': ('dog', {'outfit': 'sweater', 'oc': '#c8504a', 'hat': 'cap'}), 'h2': ('rabbit', {'outfit': 'sweater', 'oc': '#4a8ab0', 'lashes': True}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#34487c', 'oc2': '#e8c040', 'hat': 'police'}), 'sc': ('owl', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True}), 'ice': ('bear', {'outfit': 'tunic', 'oc': '#7a5a3a', 'hat': 'furhat', 'acc': ('beard',)}), 'a1': ('goat', {'outfit': 'suit', 'oc': '#4a6a4a'}), 'a2': ('fox', {'outfit': 'suit', 'oc': '#6a4a4a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:snow:mountains', 'chars': ['h1:shock:point', 'h2:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['cop:sad:chin'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'props': [('axe', 540, 1180, 1.9)], 'shots': 'pp'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['sc:shock:cheer'], 'bubble_char': 'sc', 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['ice:neutral:down'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'chars': ['a1:shout:point', 'a2:angry:fist'], 'bubble_char': 'a1', 'shots': 'wcxw'},
    {'bg': 'room:a8bcc8:floor:window', 'mood': 'night', 'chars': ['sc:worried:chin'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'mood': 'night', 'chars': ['ice:shock:cover'], 'shots': 'wcw'},
    {'bg': 'sky:day:snow:mountains', 'mood': 'night', 'chars': ['ice:happy:hold:drumstick'], 'props': [('fire', 830, 1400, 0.5)], 'shots': 'wcw'},
    {'bg': 'sky:night:snow:mountains', 'props': [('footprints', 540, 1150, 1.1)], 'shots': 'pp'},
]
GAG = [('snow|h1@.5:shock:point|', 'WHO IS THAT?!', 'R', 'boom'), ('N snow|ice@.5:worried:down>shock:cover|', 'MURDERED', 'R', 'whoosh boom')]
T0 = 2.0
LINE = 'Two hikers found a frozen body in the mountains. It turned out to be a murder. Five thousand years old.'
