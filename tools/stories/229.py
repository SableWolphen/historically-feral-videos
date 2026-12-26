MOOD = 'adventure'
CAST = {'art': ('raccoon', {'outfit': 'uniform', 'oc': '#6a7a4a', 'oc2': '#a8b07a', 'hat': 'brodie'}), 'a2': ('otter', {'outfit': 'uniform', 'oc': '#6a7a4a', 'oc2': '#a8b07a', 'hat': 'brodie'}), 'ger': ('wolf', {'outfit': 'uniform', 'oc': '#6a7078', 'oc2': '#a0a8b0', 'hat': 'helmet'}), 'gen': ('bulldog', {'outfit': 'uniform', 'oc': '#5a6a3a', 'oc2': '#e8c040', 'hat': 'captain'}), 'old': ('goat', {'outfit': 'suit', 'oc': '#4a5a7a'})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:grass:hills', 'props': [('airtank', 540, 1280, 1.05)], 'shots': 'pp'},
    {'bg': 'sky:day:grass:hills', 'chars': ['gen:determined:point'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:trees', 'chars': ['art:happy:hold:palette', 'a2:grin:hold:palette'], 'shots': 'wcxw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['a2:happy:cheer'], 'props': [('airtank', 800, 1330, 0.6)], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['art:shout:cheer', 'a2:worried:chin'], 'bubble_char': 'art', 'shots': 'wcxw'},
    {'bg': 'sky:night:grass:trees:moon', 'mood': 'night', 'chars': ['ger:shock:cover'], 'shots': 'wcw'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['ger:worried:chin'], 'props': [('radio', 800, 1330, 0.8)], 'shots': 'wcw'},
    {'bg': 'sky:day:sea', 'chars': ['gen:smug:point', 'art:laugh:cheer'], 'shots': 'wcxw'},
    {'bg': 'room:8a7058:floor:shelf', 'chars': ['old:tired:chin'], 'shots': 'wcw'},
    {'bg': 'burst:gold', 'chars': ['old:happy:wave'], 'props': [('medal', 800, 1300, 1.6)], 'shots': 'wcw'},
]
GAG = [('field|ger@.2:shock:cheer|', 'TANKS!', 'R', 'boom boom', ('airtank', 0.62, 1300, 0.95)), ('field|art@.5:laugh:cheer|', 'JUST BALLOONS!', 'Y', 'boing pop', ('airtank', 0.5, 900, 0.8, None, {'y': 640, 'd': 1.5}))]
T0 = 2.0
LINE = 'America once fought a war with tanks full of air.'
