"""Bounded native-frame inspection of local, authorized media."""
from collections import Counter
import json
import math
import cv2 as cv
import numpy as np
from video_analysis import run, palette

FLAGS = ["-v","error","-protocol_whitelist","file","-format_whitelist",
         "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm"]
LIMIT = 1200


def decode(path, seconds):
    if not 1 <= seconds <= 40:
        raise ValueError("Use 1–40 seconds")
    probe = ["ffprobe",*FLAGS]
    streams = json.loads(run(probe+["-show_streams","-of","json",str(path)]))["streams"]
    video = next((s for s in streams if s["codec_type"]=="video" and not
                  s.get("disposition",{}).get("attached_pic")),None)
    if video is None:
        raise ValueError("No video")
    track = next((s for s in streams if s["codec_type"]=="audio"),None)
    index = str(video["index"])
    meta = json.loads(run(probe+["-select_streams",index,"-read_intervals",f"%+#{LIMIT+32}",
        "-show_entries","frame=best_effort_timestamp_time","-of","json",str(path)]))["frames"]
    timestamps = [float(f["best_effort_timestamp_time"]) for f in meta[:LIMIT]]
    w,h = video["width"],video["height"]
    scale = 224/max(w,h)
    w,h = max(1,round(w*scale)),max(1,round(h*scale))
    base = ["ffmpeg","-nostdin","-xerror",*FLAGS,"-noautorotate","-i",str(path),"-t",str(seconds)]
    raw = run(base+["-map","0:"+index,"-vf",f"scale={w}:{h}:flags=area","-fps_mode","passthrough",
                    "-frames:v",str(LIMIT),"-pix_fmt","rgb24","-f","rawvideo","pipe:1"])
    frames = np.frombuffer(raw,np.uint8).reshape(-1,h,w,3)
    if len(frames)<2 or len(timestamps)<len(frames):
        raise ValueError("Missing frames or presentation timestamps")
    pts = np.array(timestamps[:len(frames)])-timestamps[0]
    if not np.isfinite(pts).all() or np.any(np.diff(pts)<=0):
        raise ValueError("Invalid frame timing")
    end = float(pts[-1]+np.median(np.diff(pts)))
    hits = []
    if track:
        buf = run(base+["-map",f"0:{track['index']}","-ar","16000","-ac","1","-f","s16le","pipe:1"])
        offset = float(track.get("start_time",timestamps[0]))-timestamps[0]
        hits = onsets(np.frombuffer(buf,"<i2").astype(float)/32768,offset,end)
    return frames,pts,end,hits,track is not None


def onsets(signal,offset,end):
    blocks = signal[:len(signal)//320*320].reshape(-1,320)
    volume = np.sqrt(np.mean(blocks**2,axis=1))
    hits = []
    for i,v in enumerate(volume):
        at = round(i*.02+offset,4)
        if (0<=at<end and v>.025 and v>2.2*max(.006,np.mean(volume[max(0,i-5):i]) if i else 0)
                and (not hits or at-hits[-1]>=.16)):
            hits.append(at)
    return hits


def motion(a,b):
    pts = cv.goodFeaturesToTrack(a,90,.015,5)
    if pts is None or len(pts)<6:
        return "uncertain"
    dest,ok,err = cv.calcOpticalFlowPyrLK(a,b,pts,None,winSize=(15,15),maxLevel=2)
    good = (ok[:,0]>0)&(err[:,0]<16)
    if good.sum()<6:
        return "uncertain"
    p,q = pts[good,0],dest[good,0]
    matrix, mask = cv.estimateAffinePartial2D(p,q,ransacReprojThreshold=.95)
    if matrix is None or mask.mean()<.67:
        return "local motion"
    h,w = a.shape
    span = np.ptp(p[mask.ravel()>0],axis=0)
    if span[0]<w*.34 or span[1]<h*.34:
        return "local motion"
    scale = math.hypot(*matrix[:,0])
    if abs(scale-1)>.004:
        return "push in" if scale>1 else "pull out"
    dx,dy = np.median(q-p,axis=0)
    if max(abs(dx),abs(dy))<.32:
        return "steady"
    return ("right" if dx>0 else "left") if abs(dx)>abs(dy) else ("down" if dy>0 else "up")


def text_bands(gray):
    h,w = gray.shape
    edges = cv.Canny(gray,65,150)
    joined = cv.morphologyEx(edges,cv.MORPH_CLOSE,np.ones((2,max(3,w//25)),np.uint8))
    contours,_ = cv.findContours(joined,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    bands = []
    for c in contours:
        x,y,b,a = cv.boundingRect(c)
        if b>=.15*w and b>=2.6*a and 3<=a<=.15*h and np.mean(edges[y:y+a,x:x+b])>32:
            bands.append([round(v,3) for v in (x/w,y/h,b/w,a/h)])
    return sorted(bands,key=lambda v:-v[2]*v[3])[:5]


def analyze(path,seconds,previews=None):
    frames,pts,end,hits,has_audio = decode(path,seconds)
    rows,starts,previous = [],[0],None
    for i,frame in enumerate(frames):
        gray = cv.cvtColor(frame,cv.COLOR_RGB2GRAY)
        delta = float(cv.absdiff(frame,frames[i-1]).mean()/255) if i else 0
        # A low-contrast cut can stand out from its immediate neighbours.
        isolated = (.06<delta<=.15 and 0<i<len(frames)-1 and
                    delta>4*max(rows[-1]["change"],cv.absdiff(frame,frames[i+1]).mean()/255))
        cut = (delta>.15 or isolated) and pts[i]-pts[starts[-1]]>=.18
        if cut:
            starts.append(i)
        move = "cut" if cut else motion(previous,gray) if i else "opening"
        rows.append(dict(frame=i,seconds=round(float(pts[i]),6),change=round(delta,5),motion=move))
        previous = gray
    # A wipe spreads one large change across several smaller frame differences.
    gradual = set()
    for i in range(1,len(rows)-3):
        if rows[i]["change"]<.038 or rows[i-1]["change"]>=.038:
            continue
        j = i
        while j<len(rows) and rows[j]["change"]>=.038 and pts[j]-pts[i]<.5:
            j += 1
        if (j-i>=3 and all(abs(pts[i]-pts[k])>.18 for k in starts)
                and cv.absdiff(frames[i-1],frames[j-1]).mean()/255>.24):
            starts.append(i)
            gradual.add(i)
    starts.sort()
    scenes = []
    for a,b in zip(starts,starts[1:]+[len(rows)]):
        mid = (a+b)//2
        frame = frames[mid]
        tiny = cv.resize(frame,(40,40),interpolation=cv.INTER_AREA)
        group = rows[a+1:b]
        counts = Counter(r["motion"] for r in group)
        change = round(sum(r["change"] for r in group)/max(1,len(group)),5)
        dominant = counts.most_common(1)[0][0] if counts else "uncertain"
        technique = ("hold" if change<.001 else "layer animation" if dominant=="steady"
                     else "unresolved" if dominant=="uncertain" else "apparent "+dominant)
        start = rows[a]["seconds"]
        stop = rows[b]["seconds"] if b<len(rows) else end
        scenes.append(dict(start=start,end=round(stop,6),sample=mid,technique=technique,
            transition="opening" if not a else "gradual" if a in gradual else "hard",
            motion_counts=dict(counts),change=change,palette=palette(tiny.tobytes()),
            text_boxes=text_bands(cv.cvtColor(frame,cv.COLOR_RGB2GRAY)),
            accents=[t for t in hits if start<=t<stop]))
        if previews is not None:
            marked = cv.cvtColor(frame,cv.COLOR_RGB2BGR)
            h,w = gray.shape
            for x,y,b,d in scenes[-1]["text_boxes"]:
                cv.rectangle(marked,(round(x*w),round(y*h)),(round((x+b)*w),round((y+d)*h)),(63,245,89),1)
            name = f"sample-{mid}.jpg"
            (previews/name).write_bytes(cv.imencode(".jpg",marked)[1].tobytes())
            scenes[-1]["preview"] = name
    return dict(seconds=round(end,5),frame_count=len(rows),limit_reached=len(rows)==LIMIT,
                has_audio=has_audio,accents=hits,scenes=scenes,frames=rows)
