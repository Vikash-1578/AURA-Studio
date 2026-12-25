"""Generate an original cylindrical wrap in the host Python process."""
from PIL import Image, ImageDraw
from night_art import font
import math


def label(spec, output):
    orange, ink, cream = (spec[k] for k in ("body", "ink", "cream"))
    im = Image.new("RGB",(3072,2048),orange)
    d = ImageDraw.Draw(im)
    cx = 1536
    def lettering(x,y,text,height,width,fill,style="bold",angle=0):
        f = font(style, max(height,40))
        mask = Image.new("L",(int(f.getlength(text))+200,height*3))
        ImageDraw.Draw(mask).text((50,0),text,font=f,fill=255)
        mask = mask.crop(mask.getbbox()).resize((width,height),Image.Resampling.LANCZOS)
        mask = mask.rotate(angle,expand=True,resample=Image.Resampling.BICUBIC)
        im.paste(fill,(x-mask.width//2,y-mask.height//2,x-mask.width//2+mask.width,y-mask.height//2+mask.height),mask)
    for i in range(2):
        for x in range(0,3072,64):
            y=245+i*1550
            d.rectangle((x,y,x+31,y+21),fill=cream if i==0 else ink)
    for x in range(3072):
        y = 1340+int(153*math.sin(4*math.pi*x/3072+.4))
        d.line((x,y,x,y+250),fill=cream)
        d.line((x,y+232,x,y+250),fill=ink)
    for x in (0,1536,3072):
        lettering(x,405,"S P A R K L I N G",47,495,ink,"mono")
        lettering(x+12,810,spec["brand"],498,939,ink,angle=8)
        lettering(x-4,778,spec["brand"],498,939,cream,angle=8)
        y=1260
        d.ellipse((x-172,y-172,x+172,y+172),fill=ink)
        d.ellipse((x-154,y-154,x+154,y+154),fill=cream)
        for i in range(9):
            d.pieslice((x-135,y-135,x+135,y+135),i*40+3,i*40+37,fill="#ef4316")
        d.ellipse((x-15,y-15,x+15,y+15),fill=cream)
        lettering(x,1625,spec["flavour"],73,705,ink)
        lettering(x,1720,spec["volume"],42,166,ink,"mono")
    for x in (768,2304):
        for i in range(3):
            d.ellipse((x-37,490+i*109,x+37,564+i*109),outline=ink,width=9)
        lettering(x,1090,"CITRUS",55,238,ink,"mono",90)
    im.save(output)
