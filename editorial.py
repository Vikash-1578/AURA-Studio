"""A fictional two-cost product story. All coordinates are in portrait pixels."""
from math import cos, radians, sin, pi
from PIL import Image, ImageDraw, ImageOps
from night_art import font, picture
from animation import curve
from motion import edge

INK, CREAM, ORANGE, BLUE, LIME = "#151831","#fff0cd","#ff592c","#2539ae","#ddf765"
MODES = ("title","press","timeline","projection","map","chart","breakdown","collage","result")


def validate(s,key):
    if key not in MODES or type(s["price"]) is not int or not 1<=s["price"]<=9999:
        raise ValueError("Invalid preset or unit price")
    def label(v):
        return isinstance(v,str) and 0<len(v.strip())<=18
    if not label(s["brand"]) or len(s["costs"])!=2 or any(
        not label(k) or type(v) is not int or v<0 for k,v in s["costs"]) or remainder(s)<0:
        raise ValueError("Use two nonnegative costs totalling at most the price")
    years = [year for year,_ in s["history"]]
    if len(years)!=3 or any(type(y) is not int or not 1000<=y<=9999 or not label(v)
                             for y,v in s["history"]) or years!=sorted(set(years)):
        raise ValueError("Provide three increasing year and label pairs")
    if len(s["route"])!=2 or any(not label(city) or type(lat) not in (float,int)
            or type(lon) not in (float,int) or not -85<=lat<=85 or not -180<=lon<=180
            for city,lat,lon in s["route"]):
        raise ValueError("Invalid locations")
    project(s["route"])


def remainder(s):
    return s["price"]-sum(v for _,v in s["costs"])


def project(route):
    (_,a,b),(_,c,d) = route
    unit = cos(radians((a+c)/2))
    if (a,b)==(c,d) or abs(b-d)>180:
        raise ValueError("Supply distinct regional points without crossing the dateline")
    scale = min(370/max(.0001,abs(b-d)*unit),380/max(.0001,abs(a-c)))
    return [(360+(lon-(b+d)/2)*scale*unit,630-(lat-(a+c)/2)*scale) for _,lat,lon in route]


def progress(t,start=0,end=1):
    return curve("quint",max(0,min(1,(t-start)/(end-start))))


def txt(d,x,y,line,size,color=INK,style="bold",width=610,anchor="mm"):
    line = str(line)
    face = font(style,size)
    if face.getlength(line)>width:
        face = font(style,max(9,int(size*width/face.getlength(line))))
    d.text((x,y),line,fill=color,font=face,anchor=anchor)


def photo(folder,name):
    path = folder/name
    if path.parent!=folder or path.resolve()!=path or path.suffix.lower() not in (".jpg",".png",".jpeg"):
        raise ValueError("Use an adjacent still image")
    return picture(path)


def paste(base,im,x,y,width,angle=0):
    tile = im.resize((int(width),round(width*im.height/im.width)),Image.Resampling.BILINEAR)
    if angle:
        tile = tile.rotate(angle,expand=True,resample=Image.Resampling.BICUBIC)
    base.paste(tile,(round(x-tile.width/2),round(y-tile.height/2)),tile)


def cutout(img):
    im = img.copy()
    mask = Image.new("L",im.size)
    d = ImageDraw.Draw(mask)
    pts = [(44,28),(368,28),(365,44),(391,86),(393,685),(360,748),(350,757),(85,759),(67,744),(30,697),(25,96),(46,44)]
    d.polygon([(x*im.width/430,y*im.height/830) for x,y in pts],fill=255)
    im.putalpha(mask)
    return im


def project_card(base,photo,x,y,z,yaw):
    # Pinhole projection of a yawed rectangular image plane, inverse sampled.
    focal = 850
    w,h = photo.size
    a = radians(yaw)
    u = cos(a)*focal
    b = sin(a)
    den = u-b*x
    coeff = ((z+w*b/2)/den,0,w/2-z*x/den,
             h/2*b/den,z*u/focal/den,h/2-z*y*u/focal/den,b/den,0)
    tile = photo.transform(base.size,Image.Transform.PERSPECTIVE,coeff,Image.Resampling.BILINEAR)
    base.alpha_composite(tile)


def heading(d,top,sub,color):
    txt(d,360,196,top,92,color)
    txt(d,360,287,sub,25,color,"mono")


def draw(s,key,t,folder):
    i = MODES.index(key)
    dark = key in ("title","timeline","map","breakdown","result")
    fg = CREAM if dark else INK
    bg = BLUE if key=="map" else INK if dark else ORANGE if key in ("projection","collage") else CREAM
    im = Image.new("RGBA",(720,1280),bg)
    d = ImageDraw.Draw(im)
    p = progress(t)
    price,net = s["price"],remainder(s)
    if key in ("title","projection","press","collage"):
        can = photo(folder,s["cover"])
    if key=="title":
        for k in range(16):
            r = 100+44*k+33*p
            d.ellipse((360-r,661-r,360+r,661+r),outline="#3b384b",width=2)
        txt(d,360,235-100*(1-progress(t,0,.28)),"THE COST OF",67,CREAM,"serif")
        txt(d,360,429,s["brand"],260,ORANGE)
        paste(im,cutout(can),360,786+685*(1-progress(t,0,.36)),342+42*p,16-26*p)
        d.ellipse((474,808,667,1001),fill=LIME)
        txt(d,570,876,"INR",24,INK,"mono")
        txt(d,570,940,price,83,INK,width=154)
    elif key=="press":
        page = Image.new("RGBA",(603,847),"#f8e5bb")
        pen = ImageDraw.Draw(page)
        txt(pen,301,75,"The Market Post",65,INK,"serif",551)
        for y in [132,140,314,787]:
            pen.line((24,y,579,y),fill=INK,width=3)
        txt(pen,301,177,"FICTIONAL EDITION   /   RETAIL",22,INK,"mono")
        txt(pen,301,254,"A CAN GOES TO MARKET",60,INK,width=551)
        page.paste(ImageOps.colorize(ImageOps.grayscale(can.resize((228,426))),INK,CREAM),(29,338))
        for row in range(20):
            pen.line((281,344+row*21,560-(row*43)%61,344+row*21),fill="#857660",width=5)
        pen.rectangle((266,454,588,635),fill=ORANGE)
        txt(pen,427,511,"COVER PRICE",27,INK,"mono")
        txt(pen,427,576,f"INR {price}",70,INK,width=298)
        paste(im,page,360,624,480+154*progress(t,0,.55),-11+17*p)
        txt(d,360,1110,"A fictional business case",32,INK,"serif")
    elif key=="timeline":
        heading(d,"HOW IT STARTED","ILLUSTRATIVE COMPANY HISTORY",fg)
        d.line((121,408,121,1012),fill="#49465a",width=4)
        d.line((121,408,121,408+546*progress(t,0,.77)),fill=ORANGE,width=6)
        for j,(year,event) in enumerate(s["history"]):
            y = 435+255*j
            q = progress(t,j*.25,j*.25+.23)
            d.ellipse((105,y-16,137,y+16),fill=LIME if q>.5 else "#55566a")
            txt(d,201+549*(1-q),y,year,106,fg,width=390,anchor="lm")
            txt(d,201+549*(1-q),y+94,event,37,ORANGE,"serif",438,"lm")
    elif key=="projection":
        detail = photo(folder,s["detail"])
        project_card(im,detail,307-115*p,625,1210-134*p,-24+16*p)
        project_card(im,cutout(can),460-192*p,641,955-87*p,23-40*p)
        d.rectangle((48,1008,672,1132),fill=INK)
        txt(d,360,1070,"FROM SHELF TO STREET",54,CREAM)
    elif key=="map":
        for x in range(0,720,45):
            d.line((x,340,x,965),fill="#4359b8")
        for y in range(340,966,45):
            d.line((0,y,720,y),fill="#4359b8")
        heading(d,"TWO CITIES","INDIA   /   SCHEMATIC LINK",fg)
        (x,y),(u,v) = project(s["route"])
        q = progress(t,.06,.76)
        d.line((x,y,u,v),fill=CREAM,width=2)
        d.line((x,y,x+(u-x)*q,y+(v-y)*q),fill=LIME,width=9)
        for j,(cx,cy) in enumerate(((x,y),(u,v))):
            d.ellipse((cx-19,cy-19,cx+19,cy+19),fill=ORANGE,outline=CREAM,width=4)
            name,lat,lon = s["route"][j]
            yy = cy+(58 if cy>=630 else -92)
            txt(d,cx,yy,name,39,fg,width=282)
            txt(d,cx,yy+41,f"{lat:.2f} / {lon:.2f}",19,fg,"mono")
        txt(d,360,1050,"City positions from GeoNames",24,fg,"mono")
        txt(d,360,1093,"Direct link, not a road route",24,fg,"mono")
    elif key=="chart":
        heading(d,"THE COSTS","INR PER CAN   /   ZERO BASELINE",fg)
        for j,(name,val) in enumerate([("SALE",price),*s["costs"]]):
            y = 435+236*j
            q = progress(t,.16*j,.47+.16*j)
            txt(d,62,y,name,32,INK,"mono",418,"lm")
            txt(d,655,y,val,55,INK,"bold",151,"rm")
            d.rectangle((63,y+52,657,y+137),fill="#ecd9b5")
            length = round(594*q*val/price)
            if length:
                d.rectangle((63,y+52,62+length,y+137),fill=[BLUE,ORANGE,INK][j])
    elif key=="breakdown":
        heading(d,"EVERY RUPEE","SHARE OF THE SALE",fg)
        bins = [*s["costs"],("LEFT",net)]
        start = -90
        for j,(label,val) in enumerate(bins):
            col = [ORANGE,CREAM,LIME][j]
            end = start+360*val/price
            stop = min(end,-90+360*progress(t,0,.75))
            if stop>start:
                d.arc((122,357,598,833),start,stop,fill=col,width=72)
            start = end
            yy = 925+75*j
            d.ellipse((101,yy-11,123,yy+11),fill=col)
            txt(d,146,yy,label,28,fg,"mono",310,"lm")
            txt(d,616,yy,f"{val/price:.1%}",34,col,"mono",150,"rm")
        txt(d,360,556,"INR",26,fg,"mono")
        txt(d,360,638,price,105,fg,width=285)
    elif key=="collage":
        for k,col in enumerate((INK,CREAM)):
            offset = 288+360*k+160*(1-progress(t,.16*k,.5+.16*k))
            pts = [(x,offset+h+(.19 if k else -.2)*x) for x,h in enumerate(edge(720,k))]
            d.polygon(pts+[(720,1280),(0,1280)],fill=col)
        paste(im,cutout(can),356,635+42*(1-p),389,-13+21*p)
        for j,(label,val) in enumerate(s["costs"]):
            card = Image.new("RGBA",(327,107),LIME if not j else BLUE)
            txt(ImageDraw.Draw(card),164,53,f"{label}  -{val}",34,INK if not j else CREAM,"mono",298)
            q = progress(t,.18+j*.23,.46+j*.23)
            paste(im,card,202+314*j+(1-q)*(560 if j else -560),456+414*j,327,8-j*16)
    else:
        heading(d,"WHAT'S LEFT?","AFTER THE TWO LISTED COSTS",fg)
        a,b = [v for _,v in s["costs"]]
        txt(d,360,453,f"{price}  −  {a}  −  {b}",58,fg,"mono")
        txt(d,360,707,round(price-(price-net)*progress(t,0,.59)),333,LIME,width=580)
        txt(d,360,915,"INR PER CAN",35,fg,"mono")
        if t>.48:
            txt(d,360,1069+100*(1-progress(t,.48,.72)),"Other expenses still apply.",37,ORANGE,"serif")
    d.rectangle((0,0,719,108),fill=bg)
    d.rectangle((0,1161,719,1279),fill=bg)
    for y in [109,1160]:
        d.line((48,y,672,y),fill=fg,width=2)
    txt(d,48,71,"BIZ BLITZ   /   FICTIONAL CASE",22,fg,"mono",482,"lm")
    txt(d,672,71,f"{i+1:02} / 09",22,fg,"mono",122,"rm")
    label = ("TITLE SEQUENCE","NEWSPAPER","TIMELINE","PHOTO PARALLAX","ROUTE MAP","BAR CHART","INFOGRAPHIC","PAPER COLLAGE","DATA REVEAL")[i]
    txt(d,48,1206,label,25,fg,"mono",320,"lm")
    d.line((395,1206,670,1206),fill=fg,width=2)
    d.line((395,1206,395+275*t,1206),fill=LIME if dark else BLUE,width=8)
    return im
