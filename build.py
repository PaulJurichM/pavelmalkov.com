#!/usr/bin/env python3
"""Собирает сайт из src/ в docs/ (папку публикует GitHub Pages). Запуск: python3 build.py"""
import html, os, re, sys, glob, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "src")
from profile_data import RU, EN, TEXTS, EXTRA, MAIL, LINKEDIN
INDEX = False   # True - разрешить поисковикам показывать сайт
SITE = "https://pavelmalkov.com/"
PAIR = {"index": "index", **{t[0]: t[1] for t in TEXTS}, **dict(EXTRA)}   # английская страница -> русская
E_ = lambda s: html.escape(s, quote=False)

def smap(d):
    n, b = d["stations"], E_(d["back"]); xs = [70, 390, 710, 1030]
    lab = lambda x, i: f'<text x="{x}" y="50" text-anchor="middle">{E_(n[i])}</text>'
    dot = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="15" fill="#00463c" stroke="{c}" stroke-width="8"/>'
    C, L = "#ff6f59", "#e6f5c8"; dash = f'fill="none" stroke="{C}" stroke-width="10" stroke-dasharray="20 13"'
    wide = (f'<svg class="map wide" viewBox="-12 0 1124 235" role="img" aria-label="{E_(" - ".join(n))}; {b}"><path d="M70 95H710" stroke="{L}" stroke-width="12"/>'
      f'<path d="M710 95H1030V160Q1030 195 995 195H105Q70 195 70 160V95" {dash}/>' + "".join(lab(x, i) + dot(x, 95, C if i == 3 else L) for i, x in enumerate(xs))
      + f'<rect x="350" y="176" width="400" height="38" fill="#00463c"/><text class="b" x="550" y="202" text-anchor="middle">{b}</text></svg>')
    ys = [35, 125, 215, 305]
    tall = (f'<svg class="map tall" viewBox="0 0 340 385" aria-hidden="true"><path d="M100 35V215" stroke="{L}" stroke-width="12"/><path d="M100 215V305H50Q25 305 25 280V60Q25 35 50 35H100" {dash}/>'
      + "".join(dot(100, y, C if i == 3 else L) + f'<text x="134" y="{y+9}">{E_(n[i])}</text>' for i, y in enumerate(ys)) + f'<text class="b" x="8" y="368" style="font-size:18px">{b}</text></svg>')
    return wide + tall

def flow(d):
    return '<ol class="flow">' + "".join(f'<li>{f"""<i class="loop"><span>{E_(d["flowback"])}</span></i>""" if i == 2 else ""}<b>{E_(a)}</b><span>{E_(t)}</span></li>' for i, (a, t) in enumerate(d["flow"])) + "</ol>"

def inline(t):
    t = E_(t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"`([^`\n]+)`", r"<code>\1</code>", t)

def md(body, d):
    fences = []
    def keep(m): fences.append(m.group(1)); return f"\n\n\x00{len(fences)-1}\x00\n\n"
    body = re.sub(r"^```[^\n]*\n(.*?)\n```\s*$", keep, body, flags=re.S | re.M); out = []
    for bl in re.split(r"\n\s*\n", body.strip()):
        ls = bl.strip("\n").split("\n")
        if m := re.fullmatch(r"\x00(\d+)\x00", bl.strip()): out.append(f"<pre><code>{E_(fences[int(m[1])])}</code></pre>"); continue
        if bl.strip() == "::map": out.append(f'<div class="mapbox">{smap(d)}</div>'); continue
        while ls and (m := re.match(r"(#{2,3}|@) (.*)", ls[0])):
            out.append(f'<p class="tag">{inline(m[2])}</p>' if m[1] == "@" else f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>"); ls = ls[1:]
        if not ls: continue
        if ls[0].startswith("|"):
            r = [[inline(c.strip()) for c in l.strip().strip("|").split("|")] for l in ls]
            out.append('<div class="table"><table><tr>' + "".join(f"<th>{c}</th>" for c in r[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in r[2:]) + "</table></div>")
        elif all(l.startswith("- ") for l in ls): out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in ls) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in ls): out.append("<ol>" + "".join("<li>" + inline(l.split(". ", 1)[1]) + "</li>" for l in ls) + "</ol>")
        else: out.append("<p>" + inline(" ".join(ls)) + "</p>")
    return "\n".join(out)

def page(slug, d, title, desc, body, lang):
    """slug - английское имя страницы. Английские лежат в корне, русские в ru/."""
    en, ru = slug + ".html", "ru/" + PAIR[slug] + ".html"; home = slug == "index"
    f = en if lang == "en" else ru; other = ru if lang == "en" else "../" + en
    base = "" if home else "index.html"; url = lambda p: SITE + p.replace("index.html", "")
    links = "".join(f'<a href="{u}">{E_(t)}</a>' for u, t in [(base or "#", d["name"])] + [(base + u, t) for u, t in d["nav"]])
    links += f'<a class="lang" lang="{d["other"][0]}" href="{other}">{d["other"][1]}</a>'
    css = open("src/style.css", encoding="utf-8").read()
    open(f"docs/{f}", "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{E_(title)}</title>
<meta name="claude:search" content="{html.escape(desc)}">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{html.escape(desc)}">
{'' if INDEX else '<meta name="robots" content="noindex">'}
<link rel="canonical" href="{url(f)}"><link rel="alternate" hreflang="en" href="{url(en)}"><link rel="alternate" hreflang="ru" href="{url(ru)}"><link rel="alternate" hreflang="x-default" href="{url(en)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2300463c'/%3E%3Ccircle cx='16' cy='16' r='8' fill='none' stroke='%23e6f5c8' stroke-width='5'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<header class="top"><div class="in"><nav>{links}</nav>{body[0]}</div></header>
<main>{body[1]}</main></body></html>""")

def read(slug, lang):
    _, h, b = open(f"src/{lang}/{slug}.md", encoding="utf-8").read().split("---\n", 2)
    return dict(l.split(": ", 1) for l in h.strip().split("\n")), b

def home(d, lang):
    k = 0 if lang == "en" else 1; photo = "photo.jpg" if lang == "en" else "../photo.jpg"
    hero = f'<div class="hero"><div class="who"><div><h1>{d["name"]}</h1><p class="role">{d["role"]}</p><p class="lead">{d["lead"]}</p></div><img src="{photo}" width="640" height="640" alt="{d["name"]}"></div>{flow(d)}<p class="cap">{d["mapnote"]}</p></div>'
    li = lambda a: "<ul>" + "".join(f"<li>{E_(x)}</li>" for x in a) + "</ul>"; h = d["h"]
    jobs = "".join(f'<article class="job"><div><p class="when">{w}</p></div><div><h3>{t}</h3><p class="r">{r}</p><p>{s}</p><details{" open" if i == 0 else ""}><summary>{d["more"]}</summary>{li(p)}</details></div></article>' for i, (t, r, w, s, p) in enumerate(d["jobs"]))
    main = (f'<section id="about"><div class="in"><h2>{h["about"]}</h2><div class="two"><div>{"".join(f"<p>{p}</p>" for p in d["about"])}</div><div><h3>{d["doing"][0]}</h3>{li(d["doing"][1])}</div></div><dl>{"".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in d["facts"])}</dl></div></section>'
      f'<section id="work"><div class="in"><h2>{h["work"]}</h2>{jobs}<article class="job"><div><p class="when">{d["earlier"][0]}</p></div><ul class="old" style="padding:0;margin:0">{"".join(f"<li><b>{a}</b><span>{b}, {c}</span></li>" for a, b, c in d["earlier"][1])}</ul></article></div></section>'
      f'<section id="texts"><div class="in"><h2>{h["texts"]}</h2><ul class="texts">{"".join(f"""<li><a href="{t[k]}.html"><b>{E_(read(t[k], lang)[0]["title"])}</b><span>{E_(t[k + 2])}</span></a></li>""" for t in TEXTS)}</ul></div></section>'
      f'<section class="end" id="contact"><div class="in"><h2>{h["contact"]}</h2><p>{d["contact"]}</p><p><a href="{LINKEDIN}">linkedin.com/in/paul-jurich</a></p><p><a href="mailto:{MAIL}">{MAIL}</a><button id="copy" type="button">{d["copy"]}</button></p></div></section>'
      f'<script>document.getElementById("copy").onclick=e=>navigator.clipboard.writeText("{MAIL}").then(()=>e.target.textContent="{d["copied"]}").catch(()=>{{}})</script>')
    page("index", d, f'{d["name"]} - {d["role"]}', d["desc"], (hero, main), lang)

shutil.rmtree("docs", ignore_errors=True); os.makedirs("docs/ru")
shutil.copy("src/photo.jpg", "docs/photo.jpg"); shutil.copy("src/CNAME", "docs/CNAME"); open("docs/.nojekyll", "w").close()
home(EN, "en"); home(RU, "ru")
for en, ru in list(PAIR.items())[1:]:
    for lang, slug, d in (("en", en, EN), ("ru", ru, RU)):
        m, b = read(slug, lang)
        page(en, d, m["title"], m["summary"], ("", f'<article class="art"><h1>{E_(m["title"])}</h1><p class="sum">{E_(m["summary"])}</p>{md(b, d)}<p style="margin-top:48px"><a href="index.html#texts">← {d["all"]}</a></p></article>'), lang)
# Старые адреса первых дней сайта ведут на новые
OLD = {"en": "index.html", **{r: f"ru/{r}.html" for e, r in PAIR.items() if r not in PAIR}}
for o, new in OLD.items():
    open(f"docs/{o}.html", "w", encoding="utf-8").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Pavel Malkov</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={new}"></head><body><a href="{new}">Continue</a></body></html>')
print("Готово:", len(glob.glob("docs/**/*.html", recursive=True)), "файлов")
