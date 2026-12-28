CREEPY = True
MOOD = 'dark'
CAST = {'kee': ('badger', {'outfit': 'coat', 'oc': '#4a4a3a', 'hat': 'cap', 'hc': '#3a3a30'}), 'lad': ('cat', {'outfit': 'dress', 'oc': '#5a4a7a', 'lashes': True, 'hat': 'bonnet', 'hc': '#c8b8a8'}), 'doc': ('owl', {'outfit': 'suit', 'oc': '#3a3a44', 'glasses': True}), 'geo': ('lion', {'outfit': 'coat', 'oc': '#c8c0b0', 'mane': '#e8e4e0'}), 'ves': ('raccoon', {'outfit': 'suit', 'oc': '#5a3a3a', 'hat': 'tophat', 'hc': '#2a2428'}), 'cou': ('greyhound', {'outfit': 'military', 'oc': '#7a2a3a', 'oc2': '#e0b040'}), 'vis': ('rabbit', {'outfit': 'coat', 'oc': '#5a6a7a', 'lashes': True})}
G = 'sky:night:grass:trees:moon'
ROWS = [
    {'bg': G, 'props': [('bellgrave', 520, 1390, 1.25)], 'shots': 'pp'},
    {'bg': 'room:4a4048:floor:curtain', 'mood': 'night', 'chars': ['lad:worried:cover', 'doc:worried:shrug'], 'shots': 'wcxw'},
    {'bg': 'room:5a4a40:floor:window', 'mood': 'night', 'chars': ['geo:worried:point'], 'bubble_char': 'geo', 'shots': 'wcw'},
    {'bg': 'room:4a4038:floor:shelf', 'mood': 'night', 'chars': ['ves:smug:point'], 'props': [('bellgrave', 800, 1330, .7)], 'shots': 'wcw'},
    {'bg': G, 'props': [('bellgrave', 640, 1390, 1.1), ('eyes', 230, 1400, .7)], 'shots': 'pp'},
    {'bg': 'room:4a3a4a:floor:columns', 'mood': 'night', 'chars': ['cou:smug:cheer'], 'props': [('bellgrave', 800, 1330, .7)], 'shots': 'wcw'},
    {'bg': G, 'chars': ['kee:shock:cover'], 'props': [('bellgrave', 800, 1330, .75)], 'shots': 'wcw'},
    {'bg': 'sky:dusk:grass:trees', 'mood': 'dusk', 'props': [('glassgrave', 540, 1390, 1.1)], 'shots': 'pp'},
    {'bg': G, 'props': [('glassgrave', 540, 1430, 1.4)], 'focus': (540, 960), 'shots': 'ppq'},
    {'bg': 'sky:dusk:grass:trees', 'chars': ['vis:worried:chin'], 'props': [('glassgrave', 790, 1350, .62, 'cloudy')], 'shots': 'wcw'},
    {'bg': G, 'props': [('bellgrave', 520, 1390, 1.25), ('eyes', 880, 1130, .6, 4)], 'shots': 'pppp'},
]
SND = {0: [(.1, 'bell'), (2.9, 'bell')], 1: [(3.4, 'heart')], 3: [(6.0, 'bell')], 4: [(2.2, 'creak')], 5: [(4.0, 'bell')], 6: [(4.4, 'bell'), (6.2, 'sting')], 7: [(3.0, 'creak')], 8: [(2.6, 'sting')], 9: [(4.2, 'whisper')], 10: [(3.0, 'heart'), (6.2, 'bell')]}

# tight version: these pictures only, two shots each
_k = [0, 1, 2, 3, 6, 8, 10]
ROWS = [dict(ROWS[i], shots=ROWS[i].get('shots', 'pp')[:2]) for i in _k]
SND = {j: [(t, s) for t, s in SND.get(i, ()) if t < 2.5] for j, i in enumerate(_k)}
HOOK_SIZE = 190
