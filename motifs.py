"""Original portrait illustrations. No invented prices, locations or measurements."""
from math import pi, sin, cos
from PIL import Image, ImageDraw
from creative import MOTIFS
from night_art import font


def frame(key, channel, t):
    biz = channel=="biz-blitz"
    bg, ink, accent, soft = (("#251952","#fff5de","#ff794e","#c7fb5d") if biz else
                             ("#0a1d29","#fff3d7","#ffad55","#83d9ca"))
    im = Image.new("RGBA",(720,1280),bg)
    d = ImageDraw.Draw(im)
    u = .5-.5*cos(pi*t)
    def text(x,y,s,size,fill=ink,style="mono"):
        face = font(style,size)
        if face.getlength(s)>608:
            face = font(style,int(size*608/face.getlength(s)))
        d.text((x,y),s,font=face,anchor="mm",fill=fill)
    def disc(x,y,r,c):
        d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def line(points,color=ink,w=5):
        d.line(points,fill=color,width=w,joint="curve")
    for x in range(40,720,32):
        for y in range(340,988,32):
            disc(x,y,1,"#635983" if biz else "#305062")
    text(360,108,"B I Z   B L I T Z" if biz else "V E R I O V A",23,soft)
    line((66,153,654,153),ink,2)
    text(360,253,MOTIFS[key][0].upper() if biz else MOTIFS[key][0],82,ink,"bold" if biz else "serif")
    if key=="tag":
        x = int(360+45*cos(pi*t))
        line((200,330,x,493),soft,8)
        for dx,dy,c in [(18,24,accent),(0,0,ink)]:
            d.polygon([(x+a+dx,b+dy) for a,b in [(0,398),(179,531),(179,940),(-179,940),(-179,531)]],c)
        disc(x,475,26,bg)
        text(x,660,"SALE",122,bg,"bold")
        for i in range(39):
            a = x-133+i*7
            line((a,794,a,878),bg,1+i%5)
    elif key=="receipt":
        d.rounded_rectangle((94,368,626,494),32,accent)
        d.rounded_rectangle((129,417,591,454),15,bg)
        end = round(603+357*u)
        d.rectangle((159,437,561,end),ink)
        for i in range(12):
            x = 159+i*33
            d.polygon([(x,end),(x+16,end+17),(x+33,end)],ink)
        text(360,510,"DEDUCTIONS",37,bg)
        for i in range(5):
            y = 592+i*73
            if y<end-16:
                line((198,y,350+39*(i%3),y),bg,9)
                line((467,y,519,y),accent,12)
    elif key=="parcel":
        def point(v):
            return 122+476*v, 790-248*v+84*sin(v*2*pi)
        for i in range(44):
            disc(*point(i/43),5,soft)
        for v in (0,1):
            disc(*point(v),22,soft)
            disc(*point(v),11,bg)
        x,y = point(.06+.88*u)
        y -= 106
        d.polygon([(x-92,y-44),(x,y-87),(x+92,y-44),(x,y)],ink)
        d.polygon([(x-92,y-44),(x,y),(x,y+109),(x-92,y+65)],accent)
        d.polygon([(x+92,y-44),(x,y),(x,y+109),(x+92,y+65)],soft)
        line((x-44,y-65,x+48,y-22,x+48,y+23),bg,17)
    elif key=="coin":
        r = 178+38*u
        for i in range(12):
            a = i*pi/6
            line([(360+v*cos(a),665+v*sin(a)) for v in (r+26,r+45+20*u)],soft,6)
        disc(375,685,r,accent)
        disc(360,665,r,soft)
        disc(360,665,r-19,bg)
        disc(360,665,r-26,soft)
        text(360,654,"?",round(r*1.28),bg,"bold")
    elif key=="clock":
        for i in range(60):
            a = i*pi/30
            line([(360+v*cos(a),670+v*sin(a)) for v in (222 if i%5 else 196,239)],ink,5)
        a = pi*(1.5+1.42*u)
        line((360,670,360+181*cos(a),670+181*sin(a)),accent,12)
        line((360,670,275,612),soft,16)
        disc(360,670,20,ink)
    elif key=="fork":
        for side in (-1,1):
            line([(360,943),(360,688),(360+side*201,467)],ink,9)
            disc(360+side*201,467,23,ink)
        disc(360+201*max(0,2*u-1),943-255*min(1,2*u)-221*max(0,2*u-1),35,accent)
    elif key=="echo":
        for i in range(5):
            r = 33+252*((t*.74+i/5)%1)
            d.ellipse((360-r,668-r,360+r,668+r),outline=soft,width=max(1,int(12-r/25)))
        disc(360,668,29,accent)
    else:
        x = 249+162*u
        for i in range(6):
            line((133,493+64*i,570,493+64*i),ink,5)
        line((x+112,735,x+219,842),accent,31)
        disc(x,617,170,soft)
        disc(x,617,153,bg)
        disc(x,617,64,accent)
        disc(x,617,25,bg)
    line((66,1080,654,1080),ink,2)
    text(360,1143,"UNIT ECONOMICS" if biz and key in ("tag","receipt","parcel","coin") else "VISUAL ESSAY",23,soft)
    return im
