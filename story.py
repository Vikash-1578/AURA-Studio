"""Prepare a review-only extractive draft from a public article."""
import json
import re
from pathlib import Path
from urllib.parse import quote, urlencode
import fieldwork


def article(lang, title, **options):
    params = dict(action="query",format="json",formatversion=2,redirects=1,titles=title,**options)
    result = json.loads(fieldwork.fetch(f"https://{lang}.wikipedia.org/w/api.php?"+urlencode(params)))
    pages = result.get("query",{}).get("pages",[])
    if len(pages)!=1 or pages[0].get("missing") or pages[0].get("ns",0)!=0:
        raise ValueError("No single article found. Try its exact Hindi Wikipedia title.")
    return pages[0]


def draft(topic,folder,online=False):
    if not online or not 1<=len(topic.strip())<=120 or "|" in topic:
        raise ValueError("Supply one public article title and --online")
    dest = Path(folder)
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new draft folder")
    title = topic.strip()
    if not re.search("[ऀ-ॿ]",title):
        page = article("en",title,prop="langlinks",lllang="hi")
        links = page.get("langlinks",[])
        if not links:
            raise ValueError("No linked Hindi article. Try a Hindi title or prepare a local brief.")
        title = links[0]["title"]
    page = article("hi",title,prop="extracts|images",explaintext=1,exintro=1,imlimit=12)
    intro = page.get("extract","").strip()
    lines = [s.strip() for s in re.split(r"(?<=[।!?])\s*",intro) if 20<=len(s.strip())<=240][:3]
    if not lines:
        raise ValueError("No usable Hindi introduction. Supply local notes.")
    titles = [i["title"].split(":",1)[-1] for i in page.get("images",[])
              if re.search(r"\.(jpg|jpeg|png)$",i["title"],re.I)
              and not re.search("flag|logo|icon|symbol|commons-logo",i["title"],re.I)]
    url = "https://hi.wikipedia.org/wiki/"+quote(page["title"].replace(" ","_"))
    beats = []
    for i,line in enumerate(lines):
        suggestion = {"commons":titles[i]} if i<len(titles) else {"query":topic}
        beats.append(dict(source="lead",support=line,text=line,media=suggestion))
    data = dict(brief=topic,channel="veriova",engine="kokoro",sources={"lead":url},
                snapshots={"lead":"reference.txt"},review_required=True,beats=beats,
                attribution="Hindi Wikipedia contributors, selected introduction sentences, CC BY-SA 4.0 "
                            "https://creativecommons.org/licenses/by-sa/4.0/ "+url)
    dest.mkdir(parents=True)
    (dest/"reference.txt").write_text(intro,encoding="utf8")
    (dest/"draft.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf8")
    return dict(draft=str(dest/"draft.json"),beats=len(beats),review_required=True,source=url)
