"""Deterministic layout and mesh generation. No Blender dependency."""
import math
from random import Random

SETS={
    "study":"study|library|desk|bookshelf|reading room|मेज|मेज़|पुस्तकालय|किताबें|किताबों",
    "lab":"lab|laboratory|science lab|प्रयोगशाला|लैब",
    "garden":"garden|courtyard|patio|बगीचे|बगीचा|आंगन|आँगन"
}


def layout(sizes):
    """Arrange oriented subjects using world-axis extents, on a common contact plane."""
    if not 1<=len(sizes)<=4:
        raise ValueError("Use 1-4 subjects")
    if any(len(s)!=3 or not all(math.isfinite(v) and v>0 for v in s) for s in sizes):
        raise ValueError("Invalid asset bounds")
    # A common scale preserves the authored size ratios across the cast.
    scales=[min(min(3.1/max(s),2.0/s[1]) for s in sizes)]*len(sizes)
    widths=[s[0]*k for s,k in zip(sizes,scales)]
    span=sum(widths)+.16*(len(widths)-1)
    factor=min(1,3.7/span)
    x=-span/2
    result=[None]*len(sizes)
    for i in ([2,0,1,3] if len(sizes)>2 else [0,1]):
        if i>=len(sizes):continue
        result[i]=((x+widths[i]/2)*factor,(0,-.42,.25,.4)[i],scales[i]*factor)
        x+=widths[i]+.16
    return result


def validate_path(p):
    pts=p.get("path")
    if (not isinstance(pts,list) or not 2<=len(pts)<=32 or
        any(not isinstance(v,list) or len(v)!=3 or
            any(type(x) not in (float,int) or not math.isfinite(x) or abs(x)>12 for x in v)
            for v in pts) or any(math.dist(a,b)<.001 for a,b in zip(pts,pts[1:]))):
        raise ValueError("Use 2-32 distinct adjacent XYZ tube points")
    r=p.get("radius")
    if type(r) not in (float,int) or not .001<=r<=.5:
        raise ValueError("Invalid tube radius")


def foliage(seed,count=48):
    """Curved, folded leaf blades with continuously varying silhouettes."""
    rand=Random(seed)
    vertices,faces=[],[]
    for leaf in range(count):
        angle=leaf*2.39996
        size=rand.uniform(.55,1.45)
        reach=rand.uniform(.42,1.05)*size
        high=rand.uniform(.6,1.7)*size
        width=rand.uniform(.045,.15)*size
        for j in range(11):
            t=j/10
            a=angle+.26*t
            dist=reach*t**1.45
            z=high*(1.65*t-.84*t*t)
            half=width*(.01+math.sin(math.pi*t)**.8)
            for k in (-1,0,1):
                vertices.append((dist*math.cos(a)-k*half*math.sin(a),
                                 dist*math.sin(a)+k*half*math.cos(a),z+.28*abs(k)*half))
                i=len(vertices)-1
                if j and k!=-1:faces.append((i-4,i-3,i,i-1))
    return vertices,faces


def expand(rows):
    """Expand a compact linear array along an arbitrary 3D direction."""
    if not isinstance(rows,list) or not 1<=len(rows)<=96:
        raise ValueError("Expected up to 96 parts")
    result=[]
    for row in rows:
        if not isinstance(row,dict):
            raise ValueError("Expected a part")
        if "repeat" not in row:
            result.append(row)
            continue
        part=dict(row)
        repeat=part.pop("repeat")
        if not isinstance(repeat,dict) or set(repeat)!={"count","step"}:
            raise ValueError("Supply repeat count and step")
        n,step=repeat["count"],repeat["step"]
        if (type(n)!=int or not 2<=n<=48 or len(result)+n>96 or not isinstance(step,list)
                or len(step)!=3 or not all(type(v) in (float,int) and abs(v)<=12 for v in step)
                or math.hypot(*step)<.001):
            raise ValueError("Invalid array")
        def shift(v):
            if not isinstance(v,list) or len(v)!=3 or not all(type(x) in (int,float) for x in v):
                raise ValueError("Invalid coordinates")
            return [x+i*d for x,d in zip(v,step)]
        for i in range(n):
            if part.get("form")=="tube":
                validate_path(part)
                result.append(dict(part,path=[shift(v) for v in part["path"]]))
            else:
                result.append(dict(part,at=shift(part.get("at"))))
    if len(result)>96:raise ValueError("Too many parts")
    return result


def interior(style):
    """Compile bounded architectural choices to reusable set geometry."""
    wall,ground,trim=style["wall"],style["floor"],style["trim"]
    def row(form,mat,at,size,count=1,dx=0,**kw):
        p=dict(form=form,material=mat,at=at,size=size,**kw)
        if count>1:p["repeat"]=dict(count=count,step=[dx,0,0])
        return p
    result=[row("box",ground,[0,0,-.15],[12,12,.3]),
            row("box",wall,[0,5.8,3],[12,.25,10]),
            row("box",trim,[0,5.52,.23],[12,.25,.46])]
    if style["structure"]=="arcade":
        result.extend([row("cylinder",wall,[-5,3.92,1.8],[.48,.48,3.6],5,2.5),
                       row("cylinder",trim,[-5,3.92,.13],[.75,.75,.26],5,2.5),
                       row("cylinder",trim,[-5,3.92,3.5],[.7,.7,.19],5,2.5),
                       dict(form="tube",material=wall,radius=.24,
                            path=[[-5+1.25*(1-math.cos(i*math.pi/8)),3.92,3.6+1.25*math.sin(i*math.pi/8)] for i in range(9)],
                            repeat=dict(count=4,step=[2.5,0,0]))])
    else:
        count=24 if style["structure"]=="slats" else 7
        result.append(row("box",trim,[-5.5,5.35,3],[.13,.32,8],count,11/(count-1)))
        for h in (.9,3.4,5.8):
            result.append(row("box",trim,[0,5.25,h],[12,.37,.09]))
    if style["furnishing"]=="display":
        result.extend([row("box",ground,[-4,3, .63],[1.42,1.25,1.26],5,2),
                       row("box",trim,[-4,3,1.31],[1.5,1.34,.1],5,2),
                       row("sphere","porcelain",[-4,3,1.79],[.86,.86,.86],5,2)])
    elif style["furnishing"]=="bench":
        result.extend([row("box",trim,[0,3.2,.85],[9,1.1,.16]),
                       row("box",wall,[-4,3.2,.39],[.26,.94,.78],5,2)])
    else:
        result.extend([row("box",wall,[-4,3,.74],[1.68,1.25,1.48],5,2),
                       row("box",trim,[-4,2.33,1],[.7,.1,.1],5,2)])
    return dict(environment="custom",light=style["light"],dressing=result,motion="still")


def respect_script(line,style):
    from asset_factory import matches,LIGHTS
    choices=dict(style)
    for field,vocab in (("light",LIGHTS),
                        ("structure",{"arcade":"arches|arched|archway|arcade|मेहराब|मेहराबें",
                                      "slats":"slatted|slats","panel":"panelled|panels"}),
                        ("furnishing",{"bench":"bench|benches","cabinets":"cabinets","display":"plinths"})):
        cues=matches(line,vocab)
        if cues:choices[field]=cues[0]
    for field,nouns in (("wall",("wall","walls","arches")),("floor",("floor","flooring")),
                        ("trim",("trim","accents"))):
        cues=matches(line,{m:"|".join(m+" "+n for n in nouns)
                           for m in ("stone","walnut","steel","porcelain","anodized","copper","brass")})
        if cues:choices[field]=cues[0]
    return choices


def local_set(line,model):
    import json
    import http.client
    import re
    if not re.fullmatch(r"[A-Za-z0-9_.:-]{1,120}",model) or "cloud" in model.lower():
        raise ValueError("Use a local model")
    finishes=["stone","walnut","steel","porcelain","anodized","copper","brass"]
    fields=dict(wall=finishes,floor=finishes,trim=finishes,structure=["arcade","slats","panel"],
                furnishing=["display","bench","cabinets"],light=["day","night","sunset"])
    schema=dict(type="object",properties={k:dict(type="string",enum=v) for k,v in fields.items()},
                additionalProperties=False,required=list(fields))
    body=json.dumps(dict(model=model,system="Select the architectural structure, furniture, materials and lighting best suited to this script. Return JSON.",
                         prompt=line,format=schema,stream=False,keep_alive=0,options=dict(seed=42,temperature=.1,num_predict=256)))
    conn=http.client.HTTPConnection("127.0.0.1",11434,timeout=120)
    try:
        conn.request("POST","/api/generate",body,{"Content-Type":"application/json"})
        response=conn.getresponse()
        if response.status!=200:raise ValueError("Local set design unavailable")
        style=json.loads(json.loads(response.read(65536))["response"])
        if not isinstance(style,dict) or any(style.get(k) not in v for k,v in fields.items()):
            raise ValueError("Unrecognized architecture or finish")
        return interior(respect_script(line,style))
    finally:
        conn.close()
