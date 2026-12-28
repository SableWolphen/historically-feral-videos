CREEPY = True
MOOD = 'dark'
CAST = {'pet': ('goat', {'outfit': 'sweater', 'oc': '#6a7a5a', 'glasses': True}), 'wif': ('sheep', {'outfit': 'dress', 'oc': '#6a5a8a', 'lashes': True}), 'mai': ('rabbit', {'outfit': 'apron', 'oc': '#5a7a8a', 'lashes': True}), 'cop': ('bulldog', {'outfit': 'uniform', 'oc': '#2c3a5a', 'oc2': '#e0c050', 'hat': 'police', 'hc': '#1c2844'}), 'cop2': ('dog', {'outfit': 'uniform', 'oc': '#2c3a5a', 'oc2': '#e0c050', 'hat': 'police', 'hc': '#1c2844'}), 'con': ('weasel', {'outfit': 'coat', 'oc': '#3a3a3a', 'hairstyle': 'messy'}), 'nei': ('cat', {'outfit': 'dress', 'oc': '#8a5a5a', 'lashes': True})}
H = 'room:5a4a4a:floor:window'; C = 'room:4a4048:floor:stone'
ROWS = [
    {'bg': C, 'mood': 'night', 'props': [('hatch', 540, 1130, 1.7, 'eyes')], 'shots': 'pp'},
    {'bg': H, 'mood': 'night', 'chars': ['pet:tired:down'], 'shots': 'wcw'},
    {'bg': C, 'mood': 'night', 'props': [('hatch', 540, 1000, 1.5, 'shut')], 'chars': [], 'shots': 'pp'},
    {'bg': H, 'mood': 'night', 'chars': ['con:smug:hold:drumstick'], 'shots': 'wcw'},
    {'bg': H, 'mood': 'night', 'chars': ['pet:shock:point'], 'props': [('shadow', 820, 1330, 1.0, 'red')], 'fx': ['flash'], 'shots': 'wcw'},
    {'bg': C, 'mood': 'night', 'chars': ['cop:smug:point', 'cop2:neutral:chin'], 'bubble_char': 'cop', 'shots': 'wcxw'},
    {'bg': H, 'mood': 'night', 'chars': ['wif:worried:down', 'mai:shock:cover'], 'shots': 'wcxw'},
    {'bg': H, 'mood': 'night', 'chars': ['mai:shock:cheer', 'wif:sad:down'], 'bubble_char': 'mai', 'shots': 'wcxw'},
    {'bg': 'sky:night:grass:trees', 'chars': ['nei:worried:point'], 'props': [('house', 800, 1300, .9), ('eyes', 800, 1190, .32)], 'shots': 'wcw'},
    {'bg': C, 'mood': 'night', 'props': [('hatch', 540, 1000, 1.5, 'legs')], 'shots': 'ppp'},
    {'bg': C, 'mood': 'night', 'chars': ['cop:shock:point', 'con:tired:down'], 'props': [('hatch', 540, 640, .7, 'empty')], 'shots': 'wxcw'},
    {'bg': C, 'mood': 'night', 'props': [('hatch', 540, 1130, 1.7, 'eyes')], 'shots': 'pp'},
]
SND = {0: [(.1, 'creak'), (1.4, 'steps')], 2: [(4.6, 'creak')], 3: [(1.0, 'steps'), (4.6, 'creak')], 4: [(.9, 'sting')], 5: [(4.2, 'whisper')], 6: [(2.4, 'steps')], 8: [(2.0, 'heart')], 9: [(1.4, 'snap'), (3.6, 'sting')], 10: [(1.0, 'heart')], 11: [(.6, 'steps'), (3.2, 'creak')]}

# tight version: these pictures only, two shots each
_k = [0, 2, 3, 4, 5, 6, 8, 9, 11]
ROWS = [dict(ROWS[i], shots=ROWS[i].get('shots', 'pp')[:2]) for i in _k]
SND = {j: [(t, s) for t, s in SND.get(i, ()) if t < 2.5] for j, i in enumerate(_k)}
HOOK_SIZE = 190
