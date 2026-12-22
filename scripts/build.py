"""Regenerate the island profile from profile.json."""
import argparse
import html
import json
import re
import sys
import textwrap
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

from illustrations import PATTERNS, icon
from island import render
from pixels import pixel_text

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
BG, EDGE, PAPER, MUTED = "#192b3e", "#38546a", "#fff1cd", "#b8ccce"
MINT, GOLD, APRICOT = "#83d5bc", "#ffd18d", "#ffa58a"
ACCENTS = dict(devices=MINT, chess=GOLD, redirect="#93cfe1", glass="#e9b2d4", saturn=APRICOT)
ESC = html.escape


def svg(w, h, alt, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{ESC(alt)}</title>{body}</svg>\n'


def panel(w, h, fill=BG):
    # Clipped corners and the two short copper highlights recur on every panel.
    return (f'<path fill="{fill}" stroke="{EDGE}" d="M7 1H{w-8}v3h4v4h3v{h-16}h-3v4h-4v3H7v-3H3v-4H1V8h2V4h4Z"/>'
            f'<path d="M9 4h16M4 9v8" fill="none" stroke="#587282"/>')


def label(text, x, y, size=16, color=PAPER, bold=False, mono=False, anchor="start"):
    font = "monospace" if mono else "Verdana,Arial,sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{ESC(str(text))}</text>'


def lines(text, width, x, y, size, step, color=MUTED):
    words=textwrap.wrap(text,width) or [""]
    return "".join(label(s,x,y+i*step,size,color) for i,s in enumerate(words)), len(words)


def section(title):
    size = min(2.7, 255/max(1,len(title)*6))
    start=(350-(len(title)*6-1)*size)/2
    rails = (f'<path stroke="#63968f" stroke-width="2" d="M4 20H{start-12}M{350-start+12} 20h{start-16}"/>'
             f'<path fill="{GOLD}" d="M2 17h6v6H2zm340 0h6v6h-6z"/>')
    plaque=f'<rect x="{start-9}" y="3" width="{350-2*start+18}" height="34" rx="2" fill="{BG}"/>'
    return svg(350,40,title,rails+plaque+pixel_text(title,start,20-size*3.5,size,MINT))


def project(item):
    art=item["art"]
    accent=ACCENTS[art] if art in ACCENTS else GOLD
    body,count=lines(item["description"],32,15,108,14.5,19)
    h= max(197,125+count*19+15)
    scale=min(2.8,245/max(1,6*len(item["name"])))
    detail=label(item["category"],15,83,12,accent,True,True)
    badge=f'<path d="M215 9h47v47h-47z" fill="#294152"/>{icon(art,219,17,2.45,accent)}'
    title=pixel_text(item["name"],15,61-7*scale,scale,PAPER)
    stripe=f'<path d="M15 18h22m4 0h6" stroke="{accent}" stroke-width="4"/>'
    foot=label(item["linkLabel"],15,h-12,12,PAPER,True,True)
    arrow=f'<path d="M244 {h-14}h11m-4-4 4 4-4 4" fill="none" stroke="{accent}" stroke-width="2"/>'
    return svg(276,h,item["name"],panel(276,h)+stripe+badge+title+detail+body+
               f'<path d="M15 {h-34}h245" stroke="{EDGE}"/>'+foot+arrow)


def intro(p, width):
    size=16
    words=textwrap.wrap(p["bio"], max(12,int((width-44)/(size*.55))))
    height=65+len(words)*23
    content=pixel_text('About Darsh' if p['name']=='Darsh Nanavati' else 'About me',19,15,2.2,MINT)
    content+=label(p["role"],width-18,30,13,GOLD,False,True,"end")
    for i,line in enumerate(words):
        content+=label(line,20,63+i*23,size)
    return svg(width,height,p["bio"],panel(width,height)+content)


def chip(text, color, arrow=False):
    w=max(92, int(len(text)*8.9)+48)
    return svg(w,36,text,panel(w,34)+f'<rect x="13" y="14" width="6" height="6" fill="{color}"/>'+
               label(text,26,22,14,PAPER,True,True)+(label("↗",w-20,21,13,color) if arrow else "")),w


def record(title, description, art, width, accent, kicker=""):
    start=72
    content,n=lines(description,max(20,int((width-start-16)/7.9)),start,65,15,21)
    h=max(95,72+n*21)
    shape=icon(art,14,25,3.5,accent)
    return svg(width,h,title,panel(width,h)+shape+label(kicker,start,19,11,accent,True,True)+
               label(title,start,42,min(21,(width-start-15)/max(1,len(title)) * 1.65),PAPER,True)+content)


def stat(item):
    w,h=190,86
    value=str(item["value"])
    wave=''.join(f'M{x} 76h9v-2h9v2h9' for x in range(-28,205,27))
    sea=(f'<defs><clipPath id="water"><rect x="5" y="66" width="180" height="15"/></clipPath></defs>'
         f'<g clip-path="url(#water)"><path class="ripple" d="{wave}" fill="none" stroke="#4e938c" stroke-width="2"/></g>'
         '<style>@media(prefers-reduced-motion:no-preference){.ripple{animation:tide 3s linear infinite}@keyframes tide{to{transform:translateX(27px)}}}</style>')
    s=min(4.5,160/max(1,6*len(value)))
    return svg(w,h,value+" "+item["label"],panel(w,h)+pixel_text(value,(w-(len(value)*6-1)*s)/2,12,s,GOLD)+
               label(item["label"],w/2,62,14,PAPER,False,False,"middle")+sea)


def link(url, content):
    if not url: return content
    u=urlsplit(url)
    if u.scheme!='https' or not u.hostname or any(c.isspace() for c in url):
        raise ValueError(f"Expected an HTTPS link: {url}")
    return f'<a href="{ESC(url)}">{content}</a>'


def img(filename, width, alt):
    return f'<img src="./assets/{filename}" width="{width}" alt="{ESC(alt)}">'


def center(items):
    return '<p align="center">\n'+'\n'.join(items)+'\n</p>'


def build(p):
    gif,still=render(p["name"])
    files={"island-walk.gif":gif,"island-rest.png":still}
    sections=["<!-- Generated from profile.json. Run python scripts/build.py to update. -->"]
    def tile(key, data, width, alt, url=None):
        if key in files: raise ValueError(f"Duplicate asset filename: {key}")
        files[key]=data
        return link(url,img(key,width,alt))
    def heading(key,title):
        sections.append(center([tile("heading-"+key+".svg",section(title),350,title)]))
    def responsive(key, renderer, alt, url=None):
        normal=tile(key+".svg",renderer(770),"100%",alt)
        files[key+"-mobile.svg"]=renderer(355)
        return link(url,f'<picture><source media="(max-width: 600px)" srcset="./assets/{key}-mobile.svg">{normal}</picture>')
    hero=img("island-walk.gif","100%",p["name"]+" · A pixel hiker walks the coast below four moai at sunset.")
    sections.append(center(['<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/island-rest.png">'+hero+'</picture>']))
    sections.append(center([responsive("intro",lambda w:intro(p,w),p["role"]+". "+p["bio"])]))
    heading("stack","Tech stack")
    stack=[]
    for i,t in enumerate(p["stack"]):
        art,w=chip(t,(MINT,GOLD,APRICOT)[i%3])
        stack.append(tile(f"skill-{i}.svg",art,w,t))
    sections.append(center(stack))
    heading("work","Project inventory")
    cards=[]
    for item in p["projects"]:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',item["id"]) or item["art"] not in ACCENTS:
            raise ValueError("Invalid project id or illustration: "+item["id"])
        alt=item["name"]+" · "+item["description"]
        cards.append(tile("project-"+item["id"]+".svg",project(item),250,alt,item["url"]))
    directory=dict(name="All repositories",category="GitHub / directory",art="flag",
                   description="Browse the rest of my public code and follow what I’m working on.",linkLabel="Open GitHub")
    cards.append(tile("directory.svg",project(directory),250,"Browse all public repositories",
                      "https://github.com/"+p["handle"]+"?tab=repositories"))
    for i in range(0,len(cards),3): sections.append(center(cards[i:i+3]))
    if p["contributions"]:
        heading("source","Open source")
    for i,c in enumerate(p["contributions"]):
        sections.append(center([responsive(f"contribution-{i}",lambda w:record(c["title"],c["description"],"code",w,MINT,"SOURCE CODE"),
                                          c["title"]+" · "+c["description"],c["url"])]))
    if p["wins"] or p["hackathons"]: heading("events","Hackathon log")
    for i,a in enumerate(p["wins"]):
        title=a["award"]+" / "+a["project"]
        sections.append(center([responsive(f"award-{i+1}",lambda w:record(title,a["description"],"trophy",w,GOLD,a["title"].upper()),
                                          a["title"]+" · "+title+" · "+a["description"],a.get("url"))]))
    if p["hackathons"]:
        entries=[]
        for i,e in enumerate(p["hackathons"]):
            detail=e.get("project") or e.get("detail") or "Participant"
            body,count=lines(detail,31,14,42,12.5,16)
            height=max(67,31+16*count+10)
            text=e["title"]+" · Participant"+(" · "+detail if detail!="Participant" else "")
            graphic=svg(248,height,text,panel(248,height,"#243749")+
                        label(e["title"],14,23,15,PAPER,True)+body)
            entries.append(tile(f"event-{i}.svg",graphic,230,text,e.get("url")))
        sections.append(center(entries))
    if p["stats"]["items"]:
        heading("stats","Island records")
        sections.append(center([tile(f"stat-{i}.svg",stat(v),185,str(v["value"])+" "+v["label"],v.get("url"))
                                for i,v in enumerate(p["stats"]["items"])]))
        day=date.fromisoformat(p["stats"]["asOf"])
        sections.append(center([f'<sub>Snapshot · {day.day} {day:%b %Y}</sub>']))
    heading("contact","Find me")
    contacts=[]
    for i,c in enumerate(p["contacts"]):
        art,w=chip(c["title"],GOLD,True)
        contacts.append(tile(f"contact-{i}.svg",art,w,c["title"],c["url"]))
    sections.append(center(contacts))
    output={ROOT/"README.md":("\n\n".join(sections)+"\n").encode("utf-8")}
    for name,data in files.items():
        if isinstance(data,str):
            ElementTree.fromstring(data)
            data=data.encode("utf-8")
        output[ASSETS/name]=data
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="verify the committed README and images")
    args=parser.parse_args()
    output=build(json.loads((ROOT/"profile.json").read_text(encoding="utf-8-sig")))
    patterns=("project-*.svg","award-*.svg","contribution-*.svg","contact-*.svg","stat-*.svg",
              "skill-*.svg","event-*.svg","heading-*.svg","postcard.svg","postcard-still.svg")
    old={p for pat in patterns for p in ASSETS.glob(pat)}-output.keys()
    changed=[p for p,data in output.items() if not p.exists() or p.read_bytes()!=data]
    if args.check and (changed or old): sys.exit("Run the generator to update: "+", ".join(p.name for p in [*changed,*old]))
    if not args.check:
        ASSETS.mkdir(exist_ok=True)
        for p in changed: p.write_bytes(output[p])
        for p in old: p.unlink()
    print(f"Verified {len(output)} profile files.")


if __name__=="__main__":
    main()
