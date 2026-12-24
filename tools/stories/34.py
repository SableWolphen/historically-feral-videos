MOOD = 'warm'
CAST = {
    'emp': ('tiger', dict(outfit='robe', oc='#e0b020', oc2='#c62828', hat='crown')),
    'off': ('crane', dict(outfit='robe', oc='#2a4a8a', oc2='#c62828', hat='cap', hc='#1c1518', hairstyle=None)),
    'panda': ('panda', dict(outfit='robe', oc='#6b2a4a', oc2='#f1b53a', hat='cap', hc='#1c1518')),
    'sail': ('otter', dict(outfit='tunic', oc='#3a5a7a', hat='bandana', hc='#c62828')),
    'painter': ('panda', dict(outfit='robe', oc='#3a6a5a', hold='pen')),
}
G = ('giraffe', 460, 1250, 1.05, '#e8b85a')
ROWS = [
    dict(bg='sky:day:street:asia', quads=[G], props=[], focus=(650, 800), shots='pq'),
    dict(bg='map:continent', labels=[('China', 760, 420), ('Indian Ocean', 400, 1200), ('East Africa', 220, 900)], route=((260, 900), (760, 560)), pin=(760, 560)),
    dict(bg='sky:day:sea', props=[('junk', 300, 1200, 0.8), ('junk', 800, 1150, 0.6)], chars=['sail:happy:wave'], shots='pw'),
    dict(bg='sky:day:sand:palms', quads=[('giraffe', 360, 1200, 0.75, '#e8b85a')], chars=[], props=[('junk', 800, 1300, 0.6)], shots='pp'),
    dict(bg='room:c98a5a:floor:columns', chars=['off:shock:down', 'panda:shock:point'], props=[('scroll', 540, 700, 1.2)]),
    dict(bg='room:c98a5a:floor:columns', chars=['painter:happy:hold:pen', 'off:happy:cheer']),
    dict(bg='room:c98a5a:floor:curtain,columns', chars=['emp:smug:wave'], bubble_char='emp', shots='wc'),
    dict(bg='sky:day:sand:asia', quads=[('giraffe', 540, 1180, 0.8, '#e8b85a')], props=[('junk', 900, 1350, 0.5)], shots='pp'),
    dict(bg='burst:gold', quads=[('giraffe', 460, 1500, 1.0, '#e8b85a')], focus=(640, 1100), shots='pq'),
]
