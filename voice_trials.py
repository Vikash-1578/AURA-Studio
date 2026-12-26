"""Generate matched local samples and preserve raw takes. Run one engine per process."""
import argparse
import json
import os
from pathlib import Path
import time
import voice
import voice_edit

TRIALS = [
    ("documentary","पहाड़ों में सुबह धीरे आती है। सबसे पहले रोशनी चोटियों पर पड़ती है।",
     "Warm male Hindi documentary narrator, natural conversational delivery"),
    ("mystery","रात के दो बज रहे थे। बाहर सिर्फ़ हवा की आवाज़ थी। फिर अचानक, सब शांत हो गया।",
     "Deep male Hindi storyteller, restrained tension, soft and serious"),
    ("investigation","तस्वीर में घड़ी पर ध्यान दीजिए। अगर दरवाज़ा नौ बजे बंद हुआ, तो ये तस्वीर दस बजे किसने ली?",
     "Indian male investigative journalist, clear Hindi, thoughtful questioning finish"),
    ("business","सौ रुपये की सेल हुई। सत्तर रुपये की लागत और बीस रुपये डिलीवरी में गए। तो बचे कितने? सिर्फ़ दस रुपये।",
     "Energetic male Hindi business presenter, conversational, precise numbers"),
]


def run(engine,folder):
    os.environ.update(HF_HUB_OFFLINE="1",TRANSFORMERS_OFFLINE="1")
    folder.mkdir(parents=True,exist_ok=True)
    started=time.monotonic()
    model=None
    for name,text,style in TRIALS:
        path=folder/name
        raw=path/"raw.wav"
        settings=dict(engine=engine,text=text,style=style if engine=="voxcpm2" else None,
                      speaker="hm_omega" if engine=="kokoro" else None)
        record=path/"settings.json"
        if path.exists():
            if not record.is_file() or json.loads(record.read_text(encoding="utf8"))!=settings:
                raise ValueError("Choose a fresh output directory for changed settings")
        else:
            path.mkdir()
            record.write_text(json.dumps(settings,ensure_ascii=False,indent=2),encoding="utf8")
        if not raw.exists():
            if model is None:
                model=voice.load_model(engine)
            samples,rate=voice.synth(engine,text,"hi",settings["speaker"],settings["style"],model=model)
            voice.export(samples,rate,raw)
        if not (path/"edit").exists():
            voice_edit.master(raw,path/"edit","biz-blitz" if name=="business" else "veriova",True)
        stats=json.loads((path/"edit/report.json").read_text())
        print(name,stats["raw_seconds"],stats["comparison"],round(time.monotonic()-started,2),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("engine",choices=["kokoro","voxcpm2"])
    parser.add_argument("folder",type=Path)
    args=parser.parse_args()
    run(args.engine,args.folder)
