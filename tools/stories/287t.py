CREEPY = True
MOOD = 'dark'
CAST = {'crew': ('raccoon', {'outfit': 'jacket', 'oc': '#5a6a8a', 'hat': 'cap', 'hc': '#8a3a3a'}), 'doc': ('owl', {'outfit': 'coat', 'oc': '#d8dce0', 'glasses': True}), 'elm': ('coyote', {'outfit': 'jacket', 'oc': '#5a4a3a', 'hat': 'fieldhat', 'hc': '#4a3a30'}), 'und': ('weasel', {'outfit': 'suit', 'oc': '#2a2830', 'hat': 'tophat', 'hc': '#1c1a22'}), 'b1': ('hyena', {'outfit': 'coat', 'oc': '#5a3a4a', 'hat': 'cap', 'hc': '#3a2a34'}), 'b2': ('rat', {'outfit': 'coat', 'oc': '#3a4a4a', 'hat': 'fieldhat', 'hc': '#3a3430'}), 'v1': ('rabbit', {'outfit': 'tunic', 'oc': '#a85a5a', 'lashes': True}), 'v2': ('dog', {'outfit': 'tunic', 'oc': '#5a7a9a'})}
D = 'room:3a2a44:floor:stone'
ROWS = [
    {'bg': D, 'mood': 'night', 'props': [('dummy', 520, 1480, .98, 'arm')], 'fx': ['flash'], 'shots': 'pp'},
    {'bg': 'sky:night:street', 'props': [('funhouse', 540, 1370, 1.0)], 'shots': 'pp'},
    {'bg': D, 'mood': 'night', 'chars': ['crew:neutral:chin'], 'props': [('dummy', 830, 1330, .72)], 'shots': 'wcw'},
    {'bg': D, 'mood': 'night', 'chars': ['crew:shock:cover'], 'props': [('dummy', 830, 1330, .72, 'arm')], 'fx': ['flash'], 'shots': 'wc'},
    {'bg': 'room:6a7a80:floor:stone', 'mood': 'night', 'chars': ['doc:shock:point'], 'props': [('eyes', 850, 760, .6)], 'shots': 'wcw'},
    {'bg': 'sky:dusk:sand:hills', 'mood': 'dusk', 'chars': ['elm:worried:shrug'], 'props': [('train', 760, 1290, .55)], 'shots': 'wcw'},
    {'bg': 'room:4a4038:floor:curtain', 'mood': 'night', 'chars': ['und:smug:point'], 'props': [('dummy', 830, 1340, .72)], 'shots': 'wcw'},
    {'bg': 'room:4a4038:floor:stone', 'mood': 'night', 'chars': ['b1:smug:point', 'b2:smug:chin'], 'bubble_char': 'b1', 'shots': 'wcxw'},
    {'bg': 'sky:night:grass:moon', 'props': [('tent', 230, 1330, 1.0, '#8a3a3a'), ('tent', 850, 1330, 1.0, '#6a4a7a'), ('dummy', 540, 1400, .85)], 'shots': 'ppp'},
    {'bg': D, 'mood': 'night', 'chars': ['v1:laugh:cheer', 'v2:laugh:point'], 'props': [('dummy', 540, 1130, .66)], 'shots': 'wcw'},
    {'bg': 'sky:night:grass:trees:moon', 'props': [('grave', 540, 1370, 1.5)], 'shots': 'pp'},
]
SND = {0: [(.1, 'snap'), (.15, 'sting')], 1: [(.4, 'creak')], 2: [(1.6, 'heart')], 3: [(.05, 'snap'), (.2, 'sting')], 4: [(2.4, 'heart')], 6: [(.3, 'creak')], 7: [(.1, 'knock')], 8: [(4.8, 'whisper')], 9: [(3.2, 'heart')], 10: [(.4, 'creak')]}

# tight version: these pictures only, two shots each
_k = [0, 2, 4, 5, 6, 7, 8, 9]
ROWS = [dict(ROWS[i], shots=ROWS[i].get('shots', 'pp')[:2]) for i in _k]
SND = {j: [(t, s) for t, s in SND.get(i, ()) if t < 2.5] for j, i in enumerate(_k)}
HOOK_SIZE = 190
