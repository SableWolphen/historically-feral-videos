MOOD = 'adventure'
CAST = {'kem': ('raccoon', {'outfit': 'coat', 'oc': '#6a2a4a', 'oc2': '#e8c040', 'hat': 'wig'}), 'turk': ('tiger', {'outfit': 'tunic', 'oc': '#c84a4a', 'hat': 'turban'}), 'emp': ('cat', {'outfit': 'dress', 'oc': '#8a4a9a', 'hat': 'crown', 'lashes': True}), 'nap': ('fox', {'outfit': 'uniform', 'oc': '#2c3f78', 'oc2': '#f4f4f4', 'hat': 'bicorne'}), 'ben': ('bulldog', {'outfit': 'coat', 'oc': '#6a5a3a', 'glasses': True}), 'm1': ('mouse', {'outfit': 'tunic', 'oc': '#6a7a5a'})}
MAPS = {}
ROWS = [
    {'bg': 'room:d8c8a0:floor:columns,curtain', 'chars': ['turk:smug:down'], 'props': [('chessbox', 540, 1420, 1.0, None, True)], 'shots': 'wcw'},
    {'bg': 'room:d8c8a0:floor:columns,curtain', 'chars': ['kem:smug:point', 'emp:happy:chin'], 'shots': 'wcxw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'props': [('chessbox', 540, 1260, 1.15)], 'shots': 'pp'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'chars': ['turk:grin:point'], 'props': [('chessbox', 540, 1420, 1.0, None, True)], 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['ben:worried:chin'], 'shots': 'wcw'},
    {'bg': 'room:d8c8a0:floor:columns,curtain', 'chars': ['nap:shock:cheer', 'turk:angry:fist'], 'shots': 'wcxw'},
    {'bg': 'room:8a7058:floor:shelf', 'chars': ['ben:neutral:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'props': [('chessbox', 540, 1260, 1.15, {'open': 1})], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['m1:tired:hold:lamp'], 'shots': 'wcw'},
    {'bg': 'room:7a5a7a:floor:columns,curtain', 'mood': 'night', 'props': [('fire', 540, 1500, 1.4), ('chessbox', 540, 1300, 1.0)], 'shots': 'pp'},
]
GAG = [('palace|nap@.5:shock:cheer|', 'CHECKMATE!', 'R', 'knock boom', ('chessbox', 0.5, 1450, 1.0, None, {'z': 3})), ('hall||', 'THE ROBOT IS...', 'Y', 'whoosh boing', ('chessbox', 0.5, 1300, 1.2, {'open': 1}))]
T0 = 2.0
LINE = 'More than two hundred years ago, a robot was beating people at chess. It even beat Napoleon.'
