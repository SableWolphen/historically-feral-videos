MOOD = 'serious'
CAST = {'eph': ('goat', {'outfit': 'tunic', 'oc': '#c8783a'}), 'sc': ('owl', {'outfit': 'tunic', 'oc': '#8a7a5a', 'glasses': True}), 'eng': ('beaver', {'outfit': 'tunic', 'oc': '#d88a3a', 'hat': 'hardhat'})}
MAPS = {1: (11.0, 5.6, 9.0, [('Lake Nyos', 10.3, 6.44, 1), ('Cameroon', 12.6, 5.2, 2), ('Yaoundé', 11.52, 3.87, 0)], None)}
ROWS = [
    {'bg': 'sky:night:sea:moon', 'props': [('gas', 540, 1150, 1.1)], 'shots': 'pp'},
    {'bg': 'map:cameroon'},
    {'bg': 'sky:day:grass:hills', 'chars': ['eph:worried:chin'], 'shots': 'wcw'},
    {'bg': 'sky:day:grass:hills', 'chars': ['eph:sad:cover'], 'bubble_char': 'eph', 'shots': 'wcw'},
    {'bg': 'sky:day:street:euro', 'chars': ['sc:worried:chin'], 'shots': 'wcw'},
    {'bg': 'sky:night:sea:moon', 'chars': ['sc:shock:point'], 'shots': 'wcw'},
    {'bg': 'sky:night:sea:moon', 'props': [('gas', 540, 1230, 1.25)], 'shots': 'pp'},
    {'bg': 'sky:night:grass:trees:moon', 'props': [('gas', 540, 1350, 1.25)], 'shots': 'pp'},
    {'bg': 'sky:day:sea', 'chars': ['eng:determined:point'], 'shots': 'wcw'},
    {'bg': 'sky:sunset:sea:sun', 'chars': ['eph:happy:down', 'eng:happy:wave'], 'shots': 'wcxw'},
]
GAG = [('N field|eph@.5:worried:down>shock:cover|', 'SO QUIET...', 'W', 'down'), ('nsea||', 'THE LAKE DID IT', 'R', 'boom whoosh', ('gas', 0.5, 1400, 1.0, None, {'y': 1050, 's': 1.4, 'd': 2.0}))]
T0 = 2.0
LINE = 'This lake killed more than seventeen hundred people. In one single night.'
