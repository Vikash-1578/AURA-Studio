"""Reusable geographic map layer: real coordinates, drawn and animated from data.

Topic-free. A subject supplies a centre, a span, a route and labelled points; the same
code serves any location. Positions are plotted on a local equirectangular projection
with a cosine correction, which is faithful over a few tens of kilometres and wrong at
continental scale. The scale bar is a great-circle distance, so it stays honest.
"""
from functools import lru_cache
import math

SIZE = (720, 1120)
MARKS = ("dot", "peak", "camp", "start")
EARTH_KM = 6371.0088


def haversine(a, b):
    lat1, lon1, lat2, lon2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    inner = (math.sin((lat2-lat1)/2)**2
             + math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2)
    return 2*EARTH_KM*math.asin(min(1, math.sqrt(inner)))


def validate(layer):
    centre = layer.get("centre")
    span = layer.get("span_km")
    if (not isinstance(centre, list) or len(centre) != 2
            or not all(isinstance(v, (int, float)) for v in centre)
            or not -90 <= centre[0] <= 90 or not -180 <= centre[1] <= 180):
        raise ValueError("Map needs centre [latitude, longitude]")
    if not isinstance(span, (int, float)) or not .5 <= span <= 400:
        raise ValueError("Map span_km must be 0.5 to 400")
    route = layer.get("route", [])
    if not isinstance(route, list) or len(route) > 60:
        raise ValueError("Map route takes up to 60 points")
    for point in route:
        if (not isinstance(point, list) or len(point) != 2
                or not -90 <= point[0] <= 90 or not -180 <= point[1] <= 180):
            raise ValueError("Each route point is [latitude, longitude]")
    marks = layer.get("points", [])
    if not isinstance(marks, list) or len(marks) > 12:
        raise ValueError("Map takes up to 12 labelled points")
    for mark in marks:
        if (not isinstance(mark, dict) or not -90 <= mark.get("lat", 999) <= 90
                or not -180 <= mark.get("lon", 999) <= 180
                or not isinstance(mark.get("label", ""), str) or len(mark.get("label", "")) > 40
                or mark.get("mark", "dot") not in MARKS):
            raise ValueError("Each map point needs lat, lon, a short label and a known mark")
    if not isinstance(layer.get("note", ""), str) or len(layer.get("note", "")) > 90:
        raise ValueError("Keep the map note under 90 characters")
    return True


def project(point, centre, span_km):
    """Local equirectangular metres, then pixels. North is up."""
    km_per_deg_lat = 111.32
    km_per_deg_lon = 111.32*math.cos(math.radians(centre[0]))
    east = (point[1]-centre[1])*km_per_deg_lon
    north = (point[0]-centre[0])*km_per_deg_lat
    scale = min(SIZE)/span_km
    return SIZE[0]/2 + east*scale, SIZE[1]/2 - north*scale


@lru_cache(maxsize=8)
def _terrain(seed, span):
    """Faint relief hatching so the map does not read as an empty rectangle."""
    from PIL import Image, ImageDraw, ImageFilter
    import random
    rng = random.Random(seed)
    base = Image.new("L", (SIZE[0]//3, SIZE[1]//3), 0)
    draw = ImageDraw.Draw(base)
    for _ in range(26):
        x, y = rng.uniform(0, base.width), rng.uniform(0, base.height)
        width, height = rng.uniform(40, 150), rng.uniform(16, 60)
        draw.ellipse((x-width/2, y-height/2, x+width/2, y+height/2),
                     fill=rng.randint(26, 64))
    return base.filter(ImageFilter.GaussianBlur(9)).resize(SIZE, Image.Resampling.BILINEAR)


def frame(layer, progress):
    from PIL import Image, ImageDraw
    from night_art import font
    validate(layer)
    centre, span = layer["centre"], float(layer["span_km"])
    ink = layer.get("ink", "#dce6f2")
    accent = layer.get("accent", "#e4664a")
    canvas = Image.new("RGBA", SIZE, (9, 16, 30, 255))
    relief = _terrain(round(centre[0]*1000) ^ round(centre[1]*1000), round(span))
    canvas.paste(Image.new("RGBA", SIZE, (54, 74, 104, 255)), (0, 0), relief)
    draw = ImageDraw.Draw(canvas)

    step = _graticule_step(span)
    lat = math.floor(centre[0]/step)*step - step*3
    while lat <= centre[0]+step*3:
        y = project((lat, centre[1]), centre, span)[1]
        draw.line((0, y, SIZE[0], y), fill=(120, 140, 170, 46), width=1)
        lat += step
    lon = math.floor(centre[1]/step)*step - step*4
    while lon <= centre[1]+step*4:
        x = project((centre[0], lon), centre, span)[0]
        draw.line((x, 0, x, SIZE[1]), fill=(120, 140, 170, 46), width=1)
        lon += step

    route = layer.get("route", [])
    if len(route) > 1:
        pixels = [project(p, centre, span) for p in route]
        shown = _partial(pixels, progress if layer.get("reveal", True) else 1.0)
        if len(shown) > 1:
            draw.line(shown, fill=accent, width=5, joint="curve")
            head = shown[-1]
            draw.ellipse((head[0]-9, head[1]-9, head[0]+9, head[1]+9), fill=accent)

    label_font = font("bold", 30)
    small = font("mono", 22)
    for mark in layer.get("points", []):
        x, y = project((mark["lat"], mark["lon"]), centre, span)
        kind = mark.get("mark", "dot")
        if kind == "peak":
            draw.polygon([(x, y-19), (x-17, y+12), (x+17, y+12)], outline=ink, width=3)
        elif kind == "camp":
            draw.line((x-16, y+12, x, y-16, x+16, y+12), fill=accent, width=4)
            draw.line((x-16, y+12, x+16, y+12), fill=accent, width=4)
        elif kind == "start":
            draw.rectangle((x-11, y-11, x+11, y+11), outline=ink, width=3)
        else:
            draw.ellipse((x-8, y-8, x+8, y+8), fill=ink)
        if mark.get("label"):
            draw.text((x+26, y-18), mark["label"], font=label_font, fill=ink)

    bar_km = _bar_length(span)
    pixels_per_km = min(SIZE)/span
    x0, y0 = 54, SIZE[1]-74
    draw.line((x0, y0, x0+bar_km*pixels_per_km, y0), fill=ink, width=4)
    for end in (x0, x0+bar_km*pixels_per_km):
        draw.line((end, y0-9, end, y0+9), fill=ink, width=4)
    draw.text((x0, y0-42), f"{bar_km:g} km", font=small, fill=ink)
    draw.line((SIZE[0]-62, y0+8, SIZE[0]-62, y0-44), fill=ink, width=4)
    draw.polygon([(SIZE[0]-62, y0-58), (SIZE[0]-71, y0-38), (SIZE[0]-53, y0-38)], fill=ink)
    draw.text((SIZE[0]-70, y0+14), "N", font=small, fill=ink)
    if layer.get("note"):
        draw.text((54, 44), layer["note"], font=small, fill=(176, 192, 214, 255))
    return canvas


def _partial(pixels, progress):
    progress = max(0.0, min(1.0, float(progress)))
    if progress >= 1:
        return pixels
    spans = [math.dist(a, b) for a, b in zip(pixels, pixels[1:])]
    target = sum(spans)*progress
    out, used = [pixels[0]], 0.0
    for (a, b), length in zip(zip(pixels, pixels[1:]), spans):
        if used+length >= target:
            share = (target-used)/max(1e-9, length)
            out.append((a[0]+(b[0]-a[0])*share, a[1]+(b[1]-a[1])*share))
            return out
        used += length
        out.append(b)
    return out


def _graticule_step(span_km):
    for step in (.01, .02, .05, .1, .25, .5, 1):
        if span_km*111.32**-1 < step*6:
            return step
    return 1


def _bar_length(span_km):
    for length in (.5, 1, 2, 5, 10, 20, 50, 100):
        if length >= span_km/4:
            return length
    return 100
