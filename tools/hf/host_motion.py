"""Deterministic, time-continuous VTuber-style acting for the long-form rigs."""
import math

def performance(who,t,expression='neutral',pose='down',amplitude=0,elapsed=9):
    if who not in ('her','him'): raise ValueError('Unknown host')
    a=max(0,min(1,float(amplitude)))
    sd=0 if who=='her' else 1.6
    phase=(t+sd)%3.9
    blink=max(0,1-abs(phase-.10)/.10)
    # Gentle attention to the other host, independent blink timing, and listener nods.
    look=(.26+.24*math.sin(t*.88+sd),.15*math.sin(t*.61+sd))
    listening=(1-a)*max(0,math.sin(t*1.27+sd))**8
    lean=.013*math.sin(t*1.1+sd)+(.03 if who=='him' else .016)*listening
    bob=3*math.sin(t*1.9+sd)+6*listening
    # Preserve scripted gestures; add quiet speaking gestures only when no gesture is written.
    if pose=='down' and a>.40 and int((t+sd)/2.8)%3==1:
        pose='point' if who=='her' else 'shrug'
    return dict(blink=blink,look=look,lean=lean,bob=bob,expression=expression,pose=pose,
                mouth=a,entry=260*(1-max(0,min(1,elapsed/.3)))**3)
