MOOD = 'adventure'
CAST = {'spo': ('retriever', {'outfit': 'suit', 'oc': '#3a5a8a'}), 'eng': ('raccoon', {'outfit': 'tunic', 'oc': '#5a8a6a', 'glasses': True}), 'fan': ('hare', {'outfit': 'sweater', 'oc': '#b06a4a'}), 'fed': ('bulldog', {'outfit': 'suit', 'oc': '#2c2c3a', 'hat': 'tophat'}), 'fd': ('bulldog', {'outfit': 'suit', 'oc': '#2c2c3a'})}
MAPS = {}
ROWS = [
    {'bg': 'room:3a3a5a:floor:window', 'mood': 'night', 'props': [('tvset', 540, 1240, 1.15, {'mask': 1})], 'shots': 'pp'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['spo:happy:point'], 'shots': 'wcw'},
    {'bg': 'room:3a3a5a:floor:window', 'mood': 'night', 'props': [('tvset', 540, 1240, 1.15, {'mask': 1})], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['eng:shout:cheer'], 'bubble_char': 'eng', 'shots': 'wcw'},
    {'bg': 'room:a8bcc8:floor:window', 'chars': ['spo:shock:shrug'], 'bubble_char': 'spo', 'shots': 'wcw'},
    {'bg': 'room:4a3a5a:floor:window', 'mood': 'night', 'chars': ['fan:happy:hold:mug'], 'shots': 'wcw'},
    {'bg': 'room:3a3a5a:floor:window', 'mood': 'night', 'props': [('tvset', 540, 1240, 1.15, {'mask': 1})], 'shots': 'pp'},
    {'bg': 'room:4a4658:floor:stone', 'mood': 'night', 'chars': ['eng:worried:hold:phone'], 'shots': 'wcw'},
    {'bg': 'room:a8987a:floor:window,shelf', 'chars': ['fd:angry:chin'], 'shots': 'wcw'},
    {'bg': 'room:3a3a5a:floor:window', 'mood': 'night', 'props': [('tvset', 540, 1240, 1.15, {})], 'shots': 'pp'},
]
GAG = [('N room:3a3a5a:floor:window||', 'LIVE TV', 'W', 'pop', ('tvset', 0.5, 1260, 1.25, {'txt': 'SPORTS/9 PM'})), ('N room:3a3a5a:floor:window||', 'WHO IS THAT?!', 'R', 'crash boom', ('tvset', 0.5, 1260, 1.25, {'mask': 1}))]
T0 = 2.0
LINE = 'In nineteen eighty seven, somebody took over live TV. And nobody ever found out who.'
