"""Continuous, motion-compensated interpolation of the approved illustrated host poses.
No new character design or generated artwork is needed.
"""
from functools import lru_cache
import math
import numpy as np

STEPS = 32

def clamp(value):
    return max(0., min(1., float(value)))

def reaction_amount(expression, elapsed):
    """A brief eased reaction, with no hard cut at either end."""
    if expression not in ('laugh', 'shock', 'shout', 'gag'):
        return 0.
    u = clamp(elapsed / 1.35)
    return math.sin(math.pi * u) ** 2

def motion_weights(amplitude, reaction):
    speech, reaction = clamp(amplitude), clamp(reaction)
    return ((1.-reaction)*(1.-speech), (1.-reaction)*speech, reaction)

class PoseMorph:
    """Use bidirectional optical flow to align line art before blending.
    Cache bounded intermediate poses rather than flipping whole sprites at a threshold.
    """
    def __init__(self, images, who):
        import cv2
        self.cv = cv2
        self.images = tuple(np.ascontiguousarray(im, dtype=np.uint8) for im in images)
        if len(self.images) != 3 or len({im.shape for im in self.images}) != 1:
            raise ValueError('Three matching-size host poses are required')
        h,w = self.images[0].shape[:2]
        yy,xx = np.mgrid[:h,:w].astype(np.float32)
        self.grid = np.stack((xx, yy), axis=-1)
        # Keep the body and hair stable. Only the facial area follows the pose warp;
        # the mouth uses an open-mouth source instead of double-exposing two lips.
        def ellipse(cx,cy,rx,ry):
            d=np.sqrt(((xx/w-cx)/rx)**2+((yy/h-cy)/ry)**2)
            v=np.clip((1.-d)/.42,0.,1.)
            return (v*v*(3.-2.*v))[...,None]
        cx=.64 if who=='her' else .48
        self.face_mask=ellipse(cx,.39,.29,.30)
        self.mouth_mask=ellipse(cx,.46,.19,.15)
        gray = [cv2.cvtColor(im,cv2.COLOR_RGB2GRAY) for im in self.images]
        self.flows = {}
        # Lazy computation: only the pairs actually used by the performance.
        self.gray = gray

    def flow(self,i,j):
        if (i,j) not in self.flows:
            cv = self.cv
            self.flows[i,j] = cv.calcOpticalFlowFarneback(
                self.gray[i],self.gray[j],None,.5,4,21,4,7,1.5,0)
        return self.flows[i,j]

    @lru_cache(maxsize=96)
    def frame(self, speech_step, reaction_step):
        weights = motion_weights(speech_step/STEPS,reaction_step/STEPS)
        active = [i for i,w in enumerate(weights) if w > 1e-6]
        if active==[0]:
            return self.images[0]
        out = np.zeros_like(self.images[0], dtype=np.float32)
        mouth = np.zeros_like(out)
        surprise = None
        for i in active:
            displacement = np.zeros_like(self.grid)
            for j in active:
                if j != i:
                    displacement += weights[j]*self.flow(i,j)
            warped = self.cv.remap(self.images[i],self.grid-displacement,None,
                self.cv.INTER_LINEAR,borderMode=self.cv.BORDER_REPLICATE)
            out += weights[i]*warped
            if i != 0: mouth += weights[i]*warped
            if i == 2: surprise = warped
        openness=1.-weights[0]
        mouth/=max(openness,1e-6)
        q=clamp(openness/.30); q=q*q*(3.-2.*q)
        mask=self.mouth_mask*q
        out=out*(1.-mask)+mouth*mask
        out=self.images[0]*(1.-self.face_mask)+out*self.face_mask
        # Strong reactions use a single warped source, not layered hair/eyes.
        if surprise is not None:
            r=clamp(weights[2]/.40); r=r*r*(3.-2.*r)
            out=out*(1.-r)+surprise*r
        return np.clip(out+.5,0,255).astype(np.uint8)

    def at(self, amplitude, reaction=0.):
        return self.frame(round(clamp(amplitude)*STEPS),round(clamp(reaction)*STEPS))
