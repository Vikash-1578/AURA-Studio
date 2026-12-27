"""Offline effect cues, dispersive gravity waves and drag-limited embers."""
from math import cos, exp, sin, sqrt, tau, isfinite
from random import Random

EFFECTS={
    "fire":"flame|flames|fire|bonfire|campfire|embers|burning logs|आग|लपटें|अलाव|अंगारे|aag|alaav",
    "smoke":"smoke|smoky|incense|steam|धुआं|धुआँ|धुएँ|धुएं|भाप|अगरबत्ती|dhua|dhuan|bhaap",
    "water":"ocean|sea|river|water|waves|ripples|lake|समुद्र|समंदर|लहरें|लहरों|झील|पानी|नदी|paani|samundar",
}
RIGS={"moon":"moonlight|moonlit|चांदनी|चाँदनी","amber":"golden hour|sunrise|sunset|सूर्यास्त|सुनहरी",
      "cool":"blue hour|cool light|नीली रोशनी","noir":"noir|low key|low-key|silhouette",
      "soft":"soft light|softbox|diffused light","storm":"lightning|thunderstorm|बिजली चमकी"}


def cues(text,match):
    # Remove common negated phrases before selecting a positive cue.
    import re
    text=re.sub(r"\b(?:no|without)\s+(?:any\s+)?(?:fire|smoke|water|flames|steam)\b","",text,flags=re.I)
    text=re.sub(r"(?:आग|धुआँ|धुआं|पानी) (?:नहीं|के बिना)","",text)
    text=re.sub(r"\b(?:water (?:bottle|bill|supply)|fire (?:alarm|insurance|department|extinguisher)|smoke detector)\b","",text,flags=re.I)
    return match(text,EFFECTS)


def direction(text,opts,match,light):
    effects=opts.get("effects",cues(text,match))
    if not isinstance(effects,list) or any(not isinstance(k,str) or k not in EFFECTS for k in effects) or len(set(effects))!=len(effects):
        raise ValueError("Use distinct fire, smoke or water effects")
    default={"night":"moon","sunset":"amber","day":"soft"}[light] if effects else "original"
    rig=opts.get("rig",next(iter(match(text,RIGS)),default))
    if rig not in (*RIGS,"original"):raise ValueError("Unknown cinematic rig")
    wind=opts.get("wind",.16)
    power=opts.get("intensity",1.)
    if type(wind) not in (int,float) or not -1<=wind<=1 or type(power) not in (int,float) or not .25<=power<=2:
        raise ValueError("Wind must be -1 to 1 and intensity .25 to 2")
    source=opts.get("source_xyz")
    if source is not None and (not isinstance(source,list) or len(source)!=3 or
        any(type(x) not in (float,int) or not isfinite(x) or abs(x)>12 for x in source)):
        raise ValueError("Use a bounded XYZ source")
    return dict(effects=effects,rig=rig,wind=wind,intensity=power,source_xyz=source)


def wave_modes(seed=83):
    rng=Random(seed)
    for i in range(14):
        length=4.5*.82**i
        k=tau/length
        a=rng.uniform(-1.2,1.2)
        yield k*sin(a),k*cos(a),sqrt(9.81*k),length*rng.uniform(.009,.026),rng.random()*tau


def heights(x,y,t,wind=.16,power=1):
    import numpy as np
    z=0.
    for kx,ky,w,amp,phase in wave_modes():
        z=z+amp*np.sin(kx*(x-wind*t)+ky*y+w*t+phase)
    return z*power


def spark(i,t,wind):
    rng=Random(100+i)
    life=rng.uniform(.55,1.65)
    age=(t+rng.random()*life)%life
    damp=(1-exp(-2*age))/2
    x=rng.uniform(-.63,.63)+rng.uniform(-.8,.8)*damp+wind*age
    y=rng.uniform(-.35,.35)+rng.uniform(-.46,.46)*damp
    z=rng.uniform(2.1,4.4)*damp+.44*age
    return (x+.06*sin(8*age+i),y,z),sin(age/life*tau/2)**2


def flicker(t):
    return 1+.13*sin(19*t)+.08*cos(31*t+.4)+.06*sin(47*t+1)
