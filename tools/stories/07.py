MOOD = 'serious'
CAST = {
    'onoda': ('shiba', dict(outfit='military', oc='#6b6a3f', oc2='#4a3a2a', hat='cap', hc='#6b6a3f', hairstyle='tuft')),
    'suzuki': ('raccoon', dict(outfit='jacket', oc='#3d7fd1', hairstyle='messy')),
    'taniguchi': ('shiba', dict(outfit='coat', oc='#4a4a52', oc2='#2a2638', fur='#b8a890', light='#ece6dc', hair='#8a8070', glasses=True, hairstyle='slick')),
}
ROWS = [
    dict(bg='sky:night:mud:jungle', chars=['onoda:determined:fist'], shots='wc'),
    dict(bg='map:island', labels=[('Lubang Island', 540, 600), ('Philippines', 540, 1500)], pin=(540, 960)),
    dict(bg='sky:day:mud:jungle', chars=['onoda:angry:hold:paper'], props=[('paper', 210, 640, 0.75), ('paper', 880, 560, 0.7)]),
    dict(bg='sky:storm:mud:jungle', chars=['onoda:tired:down'], fx=['rain']),
    dict(bg='sky:day:mud:jungle', chars=['suzuki:happy:wave', 'onoda:shock:down']),
    dict(bg='sky:sunset:mud:jungle', chars=['suzuki:worried:shrug', 'onoda:determined:fist'], fx=[]),
    dict(bg='sky:day:mud:jungle', chars=['taniguchi:sad:hold:paper', 'onoda:sad:down']),
    dict(bg='burst:sunset', chars=['onoda:sad:hold:sword']),
    dict(bg='sky:dusk:mud:jungle', props=[], chars=['onoda:tired:down'], shots='pw'),
]
