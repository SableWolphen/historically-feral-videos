CREEPY = True
MOOD = 'dark'
CAST = {'b1': ('fox', {'outfit': 'tunic', 'oc': '#6a7a4a', 'hat': 'cap', 'hc': '#5a4a3a'}), 'b2': ('terrier', {'outfit': 'tunic', 'oc': '#7a5a4a'}), 'b3': ('squirrel', {'outfit': 'tunic', 'oc': '#5a6a8a', 'hat': 'cap', 'hc': '#3a4a5a'}), 'edi': ('owl', {'outfit': 'suit', 'oc': '#3a3440', 'glasses': True}), 'cap': ('seal', {'outfit': 'coat', 'oc': '#2c3a5a', 'hat': 'captain'}), 'bur': ('hyena', {'outfit': 'coat', 'oc': '#3a2c34', 'hat': 'tophat', 'hc': '#1c1820'}), 'har': ('rat', {'outfit': 'coat', 'oc': '#3a3a30', 'hat': 'fieldhat', 'hc': '#2a2620'}), 'cur': ('badger', {'outfit': 'suit', 'oc': '#3a4a5a', 'glasses': True})}
HL = 'sky:storm:grass:mountains'; C = 'room:3a3840:floor:stone'
ROWS = [
    {'bg': C, 'mood': 'night', 'props': [('coffins', 540, 1390, 1.0)], 'shots': 'pp'},
    {'bg': HL, 'chars': ['b1:happy:point', 'b2:smile:down', 'b3:smile:down'], 'shots': 'wcw'},
    {'bg': C, 'mood': 'night', 'chars': ['b1:shock:cover'], 'props': [('coffins', 760, 1240, .5)], 'shots': 'wcw'},
    {'bg': C, 'mood': 'night', 'props': [('coffin1', 540, 1440, 1.0, 'shut')], 'shots': 'pp'},
    {'bg': C, 'mood': 'night', 'props': [('doll', 540, 1370, 1.1)], 'focus': (540, 760), 'fx': ['flash'], 'shots': 'ppq'},
    {'bg': C, 'mood': 'night', 'props': [('coffins', 540, 1390, 1.0, 'open')], 'shots': 'ppp'},
    {'bg': HL, 'chars': ['b2:laugh:cheer', 'b3:laugh:fist'], 'props': [('coffin1', 540, 960, .3, 'shut')], 'shots': 'wcxw'},
    {'bg': 'room:4a4048:floor:shelf', 'mood': 'night', 'chars': ['edi:shock:point', 'cap:sad:down'], 'bubble_char': 'edi', 'shots': 'wcxw'},
    {'bg': 'sky:night:street:euro', 'chars': ['bur:smug:chin', 'har:smug:point'], 'shots': 'wcxw'},
    {'bg': 'sky:night:grass:trees:moon', 'props': [('coffins', 540, 1400, .95, 'open')], 'shots': 'ppp'},
    {'bg': C, 'mood': 'night', 'props': [('doll', 300, 1390, 1.0), ('doll', 780, 1390, 1.0)], 'shots': 'pp'},
    {'bg': C, 'mood': 'night', 'props': [('doll', 540, 1390, 1.15)], 'focus': (540, 760), 'shots': 'ppq'},
]
SND = {0: [(1.2, 'creak'), (3.2, 'sting')], 2: [(.4, 'creak')], 3: [(4.4, 'creak')], 4: [(.1, 'sting'), (3.0, 'heart')], 5: [(3.0, 'whisper')], 6: [(.4, 'snap'), (1.4, 'snap')], 8: [(1.0, 'heart')], 9: [(2.6, 'heart')], 11: [(.5, 'whisper'), (4.6, 'sting')]}

# tight version: these pictures only, two shots each
_k = [0, 2, 3, 4, 7, 8, 9, 11]
ROWS = [dict(ROWS[i], shots=ROWS[i].get('shots', 'pp')[:2]) for i in _k]
SND = {j: [(t, s) for t, s in SND.get(i, ()) if t < 2.5] for j, i in enumerate(_k)}
HOOK_SIZE = 190
