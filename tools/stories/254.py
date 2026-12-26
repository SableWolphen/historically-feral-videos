MOOD = 'serious'
CAST = {'mar': ('sheep', {'outfit': 'apron', 'oc': '#e8ecf0', 'hat': 'chef', 'lashes': True}), 'so': ('fox', {'outfit': 'suit', 'oc': '#5a4a3a', 'hat': 'tophat', 'acc': ('mustache',)}), 'fam': ('rabbit', {'outfit': 'dress', 'oc': '#c87a8a', 'lashes': True}), 'ban': ('raccoon', {'outfit': 'suit', 'oc': '#4a5a4a'}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#34487c', 'oc2': '#e8c040', 'hat': 'police'}), 'doc': ('owl', {'outfit': 'coat', 'oc': '#eef2f4', 'oc2': '#c8d0d8', 'glasses': True})}
MAPS = {}
ROWS = [
    {'bg': 'room:c9a27a:floor:window', 'chars': ['mar:happy:hold:pail'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['fam:gag:cover', 'ban:sad:cover'], 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'chars': ['so:determined:chin'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['so:shock:hold:paper'], 'bubble_char': 'so', 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'chars': ['mar:angry:point', 'so:shock:cheer'], 'bubble_char': 'mar', 'shots': 'wcxw'},
    {'bg': 'sky:day:street:euro', 'mood': 'night', 'chars': ['cop:angry:point'], 'shots': 'wcw'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['doc:worried:hold:paper', 'mar:angry:down'], 'shots': 'wcxw'},
    {'bg': 'sky:day:sea', 'chars': ['mar:sad:down'], 'shots': 'wcw'},
    {'bg': 'room:c9a27a:floor:window', 'mood': 'night', 'chars': ['mar:worried:hold:pail'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:grass:hills:sun', 'chars': ['mar:sad:down'], 'shots': 'wcw'},
]
GAG = [('room|mar@.5:happy:cheer|', 'DINNER TIME!', 'Y', 'bell'), ('green|fam@.27:gag:cover ban@.74:gag:cover|', 'UH OH...', 'W', 'splat down')]
T0 = 2.0
LINE = 'Everywhere this cook worked, people got sick. And she never felt a thing.'
