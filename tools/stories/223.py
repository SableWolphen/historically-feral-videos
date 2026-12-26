MOOD = 'playful'
CAST = {'mar': ('boar', {'outfit': 'apron', 'oc': '#f4efe4', 'hat': 'chef', 'acc': ('mustache',)}), 'lab': ('owl', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True}), 'gov': ('moose', {'outfit': 'suit', 'oc': '#3a4a6a'}), 'v1': ('fox', {'outfit': 'suit', 'oc': '#4a4450'}), 'v2': ('sheep', {'outfit': 'dress', 'oc': '#4a4450', 'lashes': True})}
MAPS = {}
ROWS = [
    {'bg': 'sky:day:grass:trees', 'chars': ['mar:sad:hold:flower'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['mar:happy:cheer'], 'props': [('pizza', 810, 1230, 0.62)], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['lab:shout:hold:phone'], 'bubble_char': 'lab', 'shots': 'wcw'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['lab:worried:chin', 'mar:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'room:4a4658:floor:stone', 'chars': ['mar:tired:shrug'], 'props': [('pizza', 800, 1230, 0.6)], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['mar:determined:fist'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'props': [('pit', 540, 1420, 2.0), ('pizza', 540, 900, 1.0, {'n': 9, 'v': 900})], 'shots': 'pp'},
    {'bg': 'sky:day:grass:trees', 'chars': ['gov:sad:hold:scroll', 'v1:sad:down', 'v2:sad:cover'], 'shots': 'wcxw'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['lab:shock:shrug', 'mar:angry:fist'], 'shots': 'wcxw'},
    {'bg': 'burst:gold', 'chars': ['mar:smug:hold:cash'], 'shots': 'wcw'},
]
GAG = [('trees|mar@.3:sad:hold:flower|', 'GOODBYE, PIZZA', 'W', 'bell bell', ('grave', 0.76, 1420, 1.1, {'txt': 'R.I.P./PIZZA'})), ('sky:day:grass:hills|mar@.5:shout:cheer|', '30,000 PIZZAS!', 'Y', 'splat splat splat', ('pizza', 0.5, 900, 1.0, {'n': 12, 'v': 1100}))]
T0 = 2.0
LINE = 'This man held a funeral for about thirty thousand pizzas. And hundreds of people came.'
