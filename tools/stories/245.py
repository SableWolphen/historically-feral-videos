MOOD = 'adventure'
CAST = {'fel': ('cat', {'outfit': 'none', 'fur': '#3a3640', 'light': '#f4f4f4', 'lashes': True}), 'ast': ('cat', {'outfit': 'tunic', 'oc': '#e8ecf4', 'hat': 'spacecap', 'fur': '#3a3640', 'light': '#f4f4f4', 'lashes': True}), 'sc': ('owl', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True}), 'c2': ('cat', {'outfit': 'none', 'fur': '#d8904a', 'light': '#f8e8d0'}), 'dog': ('husky', {'outfit': 'tunic', 'oc': '#c8504a', 'hat': 'spacecap'}), 'ch': ('baboon', {'outfit': 'tunic', 'oc': '#4a7ab0', 'hat': 'spacecap'}), 'man': ('fox', {'outfit': 'sweater', 'oc': '#5a8a6a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:night:desert:moon', 'chars': ['ast:determined:down'], 'shots': 'wcw'},
    {'bg': 'sky:night:snow:mountains', 'chars': ['dog:happy:wave', 'ch:grin:cheer'], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['sc:smug:point'], 'bubble_char': 'sc', 'shots': 'wcw'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['c2:gag:down', 'fel:smug:down'], 'shots': 'wcxw'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['sc:happy:point', 'fel:happy:down'], 'shots': 'wcxw'},
    {'bg': 'sky:night:sea:moon', 'props': [('capsule', 540, 1000, 1.0), ('fire', 540, 1500, 1.0)], 'shots': 'pp'},
    {'bg': 'sky:night:sea:moon', 'chars': ['ast:shock:cheer'], 'props': [('moon', 830, 900, 1.0)], 'shots': 'wcw'},
    {'bg': 'sky:day:sand:hills', 'props': [('parachute', 540, 1080, 1.4)], 'shots': 'pp'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['fel:sad:down'], 'shots': 'wcw'},
    {'bg': 'sky:night:grass:moon', 'chars': ['man:happy:hold:flower', 'fel:happy:down'], 'shots': 'wcxw'},
]
GAG = [('sky:night:desert:moon|ast@.5:worried:down>shock:cheer|', '3... 2... 1...', 'Y', 'pop pop boom'), ('nsea|ast@.5:shock:cheer|', 'CAT IN SPACE!', 'W', 'whoosh bell', ('moon', 0.8, 900, 1.0))]
T0 = 2.0
LINE = 'Only one cat has ever gone to space, and come home alive. And almost nobody knows her name.'
