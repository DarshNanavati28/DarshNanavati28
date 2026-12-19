"""Build the GitHub profile with Python 3.9+ and the standard library."""

import argparse
import base64
import json
import math
import re
import sys
import textwrap
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
INK = "#143e3c"
CREAM = "#fff4d8"
MINT = "#a6d9bb"
ORANGE = "#ff8652"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "'Courier New', monospace"
SANS = "Arial, Helvetica, sans-serif"


def svg(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>\n'
            f'{body}\n</svg>\n')


def label(x, y, content, size, color=INK, font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'fill="{color}" {extra}>{escape(str(content))}</text>')


def small(x, y, content, color=INK):
    return label(x, y, content.upper(), 13, color, MONO,
                 'font-weight="bold" letter-spacing="1.4"')


def banner(p):
    photo = base64.b64encode((ROOT / "art/island.jpg").read_bytes()).decode("ascii")
    names = p["name"].strip().split(maxsplit=1)
    art = f'''
    <defs><clipPath id="edge"><rect width="1080" height="400" rx="18"/></clipPath>
    <pattern id="stripe" width="36" height="6" patternUnits="userSpaceOnUse">
    <path d="M0 6l6-6h12l-6 6Z" fill="{ORANGE}"/><path d="M18 6l6-6h12l-6 6Z" fill="{INK}"/></pattern></defs>
    <g clip-path="url(#edge)"><rect width="1080" height="400" fill="{CREAM}"/>
    <image xmlns:xlink="http://www.w3.org/1999/xlink" x="477" width="603" height="400"
      preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{photo}"/>
    <path d="M38 65h397M38 303h397" stroke="{INK}" opacity=".45"/>
    <circle cx="48" cy="39" r="10" fill="{ORANGE}"/><path d="M35 42q6-4 13 0t14 0m-25 5q6-4 12 0t12 0" fill="none" stroke="{INK}" stroke-width="2"/>
    {small(72, 44, "Island field notes")}
    {label(38, 145, names[0], min(83, 660 / max(1, len(names[0]))), INK, SERIF)}
    {label(36, 226, names[1] if len(names) > 1 else "", min(83, 660 / max(1, len(names[-1]))), INK, SERIF)}
    {label(40, 271, p["role"], min(23, 650 / max(1, len(p["role"]))), INK, SANS)}
    {small(40, 352, "@" + p["handle"])}
    <rect y="394" width="477" height="6" fill="url(#stripe)"/></g>'''
    return svg(1080, 400, p["name"] + " · Island field notes", art)


def saturn(coarse=False):
    # Sample a tilted planet and annulus onto a character grid, like GlyphLab.
    rows = []
    for row in range(26):
        chars = []
        for col in range(72):
            x, y = (col - 36) / 23, (row - 13) / 14
            u, v = x * .96 - y * .28, x * .28 + y * .96
            ring = (u / 1.39) ** 2 + (v / .27) ** 2
            sphere = x*x + y*y
            ch = " "
            if sphere < .49:
                tone = .52 - x*.32 - y*.22 + .25*math.sin((y+x*.16)*24)
                ch = ".,:;+*#@"[max(0, min(7, int(tone*8)))]
            if .68 < ring < 1.0 and (sphere >= .49 or v > 0):
                ch = "=+"[(col+row) % 2]
            if coarse and (row % 2 or col % 2):
                ch = " "
            chars.append(ch)
        rows.append(label(83, 11+row*5.25, "".join(chars), 7.4, CREAM, MONO,
                          'xml:space="preserve"'))
    return "".join(rows)


def knot():
    # Draw meridians along a trefoil. The shaded strands reveal its crossings.
    paths = []
    for strand in range(15):
        points = []
        phase = math.tau * strand / 15
        for step in range(181):
            t = math.tau * step / 180
            r = 2 + .77*math.cos(3*t) + .23*math.cos(phase)
            x = r*math.cos(2*t)
            y = r*math.sin(2*t)*.53 + math.sin(3*t)*.75 + .23*math.sin(phase)
            points.append(f"{242 + x*39:.1f},{75 + y*28:.1f}")
        shade = ["#214f49", "#327e6d", "#f7df99", "#579482"][strand//4]
        paths.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{shade}" stroke-width="1.4"/>')
    return "".join(paths)


def project_card(item):
    dark = item["art"] == "saturn"
    bg, panel, fg, accent = ((INK, "#103331", CREAM, MINT) if dark else
                             ("#f6e8c5", "#c1d8ae", INK, "#356556"))
    title_size = min(40, 672 / max(1, len(item["name"])))
    lines = textwrap.wrap(item["description"], width=51)
    divider_y = 243 + 21*len(lines)
    dots = '<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".85" fill="currentColor" opacity=".20"/></pattern>'
    study = (f'<g class="fine">{saturn()}</g><g class="coarse" opacity="0">{saturn(coarse=True)}</g>'
             if dark else f'<g class="knot">{knot()}</g>')
    art = f'''<defs>{dots}<clipPath id="card"><rect width="480" height="{divider_y+47}" rx="16"/></clipPath></defs>
    <style>@media (prefers-reduced-motion:no-preference){{
      .fine{{animation:resolve 4s ease-in-out infinite alternate}}.coarse{{animation:resolve 4s ease-in-out infinite alternate-reverse}}
      .knot{{transform-origin:242px 75px;animation:tilt 5s ease-in-out infinite alternate}}
      @keyframes resolve{{0%,35%{{opacity:1}}65%,100%{{opacity:0}}}}
      @keyframes tilt{{from{{transform:rotate(-4deg)}}to{{transform:rotate(4deg)}}}}
    }}</style>
    <g clip-path="url(#card)"><rect width="480" height="100%" fill="{bg}"/>
    <rect width="480" height="145" fill="{panel}"/><rect width="480" height="145" fill="url(#dots)" color="{fg}"/>
    {study}
    <g fill="none" stroke="{accent}" stroke-width="1.5"><path d="M17 32V17h15m416 0h15v15M17 113v15h15m416 0h15v-15"/></g>
    {small(24, 176, item["category"], accent)}
    {label(23, 220, item["name"], title_size, fg, SERIF)}
    {"".join(label(25, 249+i*21, line, 17, fg) for i, line in enumerate(lines))}
    <path d="M24 {divider_y}h431" stroke="{accent}" opacity=".45"/>
    {small(25, divider_y+30, item["linkLabel"], fg)}
    <path d="M440 {divider_y+30}l12-12m-12 0h12v12" fill="none" stroke="{accent}" stroke-width="2"/></g>'''
    return svg(480, divider_y+47, item["name"] + " — " + item["description"], art)


def href(url):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname or any(c.isspace() for c in url):
        raise ValueError(f"Expected an HTTPS link, got {url!r}")
    return escape(url, quote=True)


def link(text, url):
    return f'<a href="{href(url)}">{escape(text)}</a>' if url else escape(text)


def award_card(win):
    ribbon = '<path d="M73 100l-7 33 17-8 11 10 5-35m5-3 5 34 12-13 15 5-12-35" fill="#bf653e"/>'
    edge = []
    for i in range(160):
        angle = math.tau * i / 160
        radius = 46 + 2.4*math.cos(20*angle)
        edge.append(f"{100+radius*math.cos(angle):.2f},{65+radius*math.sin(angle):.2f}")
    lines = textwrap.wrap(win["description"], 49)
    height = max(150, 118 + len(lines)*22)
    text = "".join(label(190, 109 + i*22, line, 18) for i, line in enumerate(lines))
    art = f'''<rect width="660" height="{height}" rx="14" fill="{CREAM}"/>
    <rect x="7" y="7" width="646" height="{height-14}" rx="10" fill="none" stroke="#d2b489"/>
    <path d="M167 17v{height-34}" stroke="#d2b489" stroke-dasharray="3 5"/>
    {ribbon}<polygon points="{" ".join(edge)}" fill="{ORANGE}"/>
    <circle cx="100" cy="65" r="38" fill="none" stroke="{INK}"/>
    {label(100, 72, win["award"], min(21, 108/max(1,len(win["award"]))), INK, SERIF, 'text-anchor="middle" font-weight="bold"')}
    {small(190, 39, win["title"])}
    {label(188, 80, win["project"], min(38, 730/max(1,len(win["project"]))), INK, SERIF)}
    {text}'''
    return svg(660, height, f'{win["award"]} · {win["title"]} · {win["project"]}', art)


def center(content):
    return f'<p align="center">{content}</p>'


def heading(content):
    return f'<h2 align="center">{escape(content)}</h2>'


def image_tag(filename, width, alt):
    return f'<img src="./assets/{filename}" width="{width}" alt="{escape(alt, quote=True)}">'


def links(items):
    return ' &nbsp;·&nbsp; '.join(link(i["title"], i["url"]) for i in items)


def build(p):
    files = {"assets/postcard.svg": banner(p)}
    sections = ["<!-- Generated from profile.json by scripts/build.py. -->",
                center(image_tag("postcard.svg", "100%", f'{p["name"]} · {p["role"]}. A moai overlooks the Pacific.')),
                center(escape(p["bio"])), heading("Tech stack"),
                center(" &nbsp; ".join(f'<code>{escape(t)}</code>' for t in p["stack"])),
                heading("Selected projects")]
    cards = []
    for item in p["projects"]:
        slug = item["id"]
        path = f"assets/project-{slug}.svg"
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or path in files:
            raise ValueError("Each project needs a unique lowercase, hyphen-separated id")
        if item["art"] not in {"saturn", "knot"}:
            raise ValueError("Project art must be saturn or knot")
        files[path] = project_card(item)
        alt = f'{item["name"]}. {item["description"]} {item["linkLabel"]}.'
        cards.append(f'<a href="{href(item["url"])}">{image_tag(Path(path).name, "390", alt)}</a>')
    if cards:
        sections.append(center("\n" + "\n".join(cards) + "\n"))
    if p["contributions"]:
        sections.append(heading("Open source contributions"))
        for c in p["contributions"]:
            sections.append(center(f'<strong>{link(c["title"], c["url"])}</strong><br>{escape(c["description"])}'))
    if p["wins"] or p["hackathons"]:
        sections.append(heading("Hackathon logbook"))
        for i, w in enumerate(p["wins"], start=1):
            filename = f"award-{i}.svg"
            files[f"assets/{filename}"] = award_card(w)
            alt = f'{w["award"]} at {w["title"]} — {w["project"]}. {w["description"]}'
            card = image_tag(filename, "600", alt)
            if w.get("url"):
                card = f'<a href="{href(w["url"])}">{card}</a>'
            sections.append(center(card))
        if p["hackathons"]:
            entries = []
            for event in p["hackathons"]:
                title = link(event["title"], event.get("url"))
                detail = event.get("project") or event.get("detail")
                entries.append(title + (f' · {escape(detail)}' if detail else ''))
            sections.append(center('<strong>Participated in</strong><br>' + '<br>'.join(entries)))
    stats = p["stats"]
    if stats["items"]:
        day = date.fromisoformat(stats["asOf"])
        sections.extend([heading("Island by numbers"),
                         center(' &nbsp;·&nbsp; '.join(f'<strong>{escape(str(s["value"]))}</strong> {link(s["label"], s.get("url"))}' for s in stats["items"])
                                + f'<br><sub>Snapshot · {day.day} {day:%b %Y}</sub>')])
    sections.extend([heading("Send a postcard"), center(links(p["contacts"]))])
    files["README.md"] = "\n\n".join(sections) + "\n"
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale outputs without writing")
    args = parser.parse_args()
    files = build(json.loads((ROOT / "profile.json").read_text(encoding="utf-8")))
    for name, content in files.items():
        if name.endswith(".svg"):
            ElementTree.fromstring(content)
    obsolete = [p for glob in ("project-*.svg", "award-*.svg") for p in ASSETS.glob(glob)
                if p.relative_to(ROOT).as_posix() not in files]
    stale = []
    for name, content in files.items():
        path = ROOT / name
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        stale.append(name)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    if args.check and (stale or obsolete):
        sys.exit("Regeneration required: " + ", ".join(stale + [p.name for p in obsolete]))
    if not args.check:
        for path in obsolete:
            path.unlink()
    print(f"{len(files)} profile files verified.")


if __name__ == "__main__":
    main()
