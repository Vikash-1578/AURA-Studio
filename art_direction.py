"""Three local treatments and a reusable contact sheet exercise."""
from PIL import Image, ImageDraw, ImageOps

LOOKS = ("original", "print", "blueprint")


def apply(image, look):
    if look == "original":
        return image
    if look not in LOOKS:
        raise ValueError("Unknown art direction")
    w, h = image.size
    grey = ImageOps.grayscale(image)
    if look == "print":
        card = ImageOps.colorize(grey, "#211e1a", "#f7e7cc", "#967653", midpoint=103)
        canvas = Image.new("RGB", image.size, "#efe4ce")
        canvas.paste(card.resize((w-68,h-118),Image.Resampling.LANCZOS),(34,48))
        draw = ImageDraw.Draw(canvas)
        draw.rectangle((34,h-49,140,h-39), "#b53d27")
        draw.line((154,h-44,w-34,h-44), "#49372d",2)
        return canvas
    from PIL import ImageFilter, ImageChops
    ink = ImageOps.colorize(grey, "#07192b", "#e6fbff", "#146788", midpoint=95)
    edges = grey.filter(ImageFilter.FIND_EDGES).point(lambda v:min(150,v))
    grid = Image.new("L", image.size)
    draw = ImageDraw.Draw(grid)
    for x in range(0,w,48):
        draw.line((x,0,x,h),14)
    for y in range(0,h,48):
        draw.line((0,y,w,y),14)
    return Image.composite(Image.new("RGB",image.size,"#83edff"),ink,ImageChops.lighter(edges,grid))


def compare(timeline, output):
    import production
    spec = production.load(timeline)
    sheet = Image.new("RGB",(810,480*len(spec["scenes"])))
    offset = 0
    for i, shot in enumerate(spec["scenes"]):
        shot.pop("treatment",None)
        image = production.compose(spec,offset+shot["frames"]//2,timeline.resolve().parent)
        for j,look in enumerate(LOOKS):
            sheet.paste(apply(image,look).resize((270,480),Image.Resampling.LANCZOS),(270*j,480*i))
        offset += shot["frames"]
    with output.open("xb") as f:
        sheet.save(f,"JPEG",quality=93)
    return dict(columns=LOOKS, shots=len(spec["scenes"]), pending="Check legibility, tone and subject fit.")
