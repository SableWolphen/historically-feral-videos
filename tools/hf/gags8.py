from gags7 import *
S_ = 'sky:day:cloudsea'
gag('207', Sc(0, S_, p('plane', .40, 640, 2.1, None, (.9, D(x=1.6, d=1.2)), z=0), p('beaverbox', .5, 900, 1.15, o_(chute=0, ex='shock'), (.9, D(y=2500, d=.55)), z=2), txt=[('PUSH!', 0, .5, 330, 280, R, None, 1.3)], shake=[.05, .9]),
    Sc(1.7, S_, p('beaverbox', .5, 1900, 1.1, o_(ex='shock'), (.02, D(y=1180, d=.3)), (1.1, D(opt=o_(ex='happy', pose='cheer'), d=.01)), z=2), p('beaverbox', .16, 2200, .4, o_(ex='shock', c='#f0c8a0'), (.4, D(y=820, d=.5)), z=0), p('beaverbox', .86, 2200, .42, o_(ex='shout', c='#e8dcc4'), (.6, D(y=700, d=.5)), z=0), txt=[('WHEEE!', 1.1, .5, 330, 240, G)], cam=(1.0, 1.05), shake=.1),
    line='Idaho once threw seventy-six beavers out of a plane. With parachutes.', snd=[(.1, 'whoosh'), (.05, 'slap'), (.9, 'down'), (1.72, 'boing'), (2.8, 'pop')])
gag('208', Sc(0, 'sky:day:street:euro', p('pigs', .66, 1330, .95, o_(n=0), (.75, D(opt=o_(n=0, gait=12), d=.01)), z=1), a('gua', .18, 1240, 1.0, 1, 'shout', 'point', None, z=2), txt=[('FREEZE!', 0, .5, 330, 230, R)], shake=[.05, .75]),
    Sc(1.75, 'room:9a7a5a:floor:columns', a('jud', .5, 1000, .95, 1, 'angry', 'point', z=0), p('pigs', .5, 1140, 1.0, o_(n=6, sow=0, gap=165, jump=70), z=2), txt=[('ALL OF YOU!', .25, .5, 330, 200, Y)], cam=(1.0, 1.06), shake=.25),
    line='This pig got arrested. And so did her six babies.', snd=[(.03, 'slap'), (.75, 'whoosh'), (1.75, 'knock'), (2.2, 'boing'), (2.6, 'boing')])
