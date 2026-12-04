"""Local preview of the home page: live page shell + about.html expanded by hand.

usage, from the repository root (needs PyYAML):
    python tools/preview_home.py . _mock.html
    python -m http.server 8765 --bind 127.0.0.1      # then open http://127.0.0.1:8765/_mock.html
Delete _mock.html before committing.


It mirrors the Liquid in _includes/pub-card.html and project-card.html; it is a
visual check only, GitHub Pages remains the real build.
"""
import glob
import html as htmllib
import os
import re
import sys
import urllib.request

import yaml

repo, out_path = sys.argv[1], sys.argv[2]
demo_figure = len(sys.argv) > 3


def read(path):
    with open(os.path.join(repo, path), encoding="utf-8") as fh:
        return fh.read()


def front_matter(text):
    _, fm, body = text.split("---", 2)
    return yaml.safe_load(fm), body


def docs(folder, url_fn):
    items = []
    for path in sorted(glob.glob(os.path.join(repo, folder, "*.md"))):
        fm, _ = front_matter(open(path, encoding="utf-8").read())
        fm["url"] = url_fn(fm, os.path.splitext(os.path.basename(path))[0])
        items.append(fm)
    return items


config = yaml.safe_load(read("_config.yml"))
author = config["author"]
pubs = docs("_publications", lambda fm, name: fm["permalink"])
projects = docs("_portfolio", lambda fm, name: "/portfolio/%s/" % name)
news = yaml.safe_load(read("_data/news.yml"))


def pub_card(p):
    image = p.get("image") or ("profile.jpg" if demo_figure and not p.get("status") else None)
    tag = "" if p.get("status") else p.get("badge", p.get("venue", ""))
    mark = "<mark>%s</mark>" % p["highlight"] if p.get("highlight") else ""
    out = ['<article class="pub%s">' % ((" pub--wide" if p.get("image_wide") else " pub--figure") if image else "")]
    if image:
        out.append('<a class="pub__figure" href="%s"><img src="/images/%s" alt=""></a>' % (p["url"], image))
    out.append('<div class="pub__body"><p class="pub__tag">%s%s</p>' % (tag, mark))
    out.append('<h3><a href="%s">%s</a></h3>' % (p["url"], htmllib.escape(p["title"])))
    if p.get("authors"):
        out.append('<p class="pub__authors">%s</p>' % p["authors"].replace("Y. Bardes", "<strong>Y. Bardes</strong>"))
    if p.get("venue"):
        out.append('<p class="pub__venue">%s</p>' % p["venue"])
    if not p.get("status") and p.get("excerpt"):
        out.append('<p class="pub__summary">%s</p>' % p["excerpt"])
    links = '<a href="%s">Details</a>' % p["url"]
    for link in p.get("links") or []:
        links += '<a href="%s">%s</a>' % (link["url"], link["label"])
    out.append('<p class="pub__links">%s</p></div></article>' % links)
    return "".join(out)


def project_card(p):
    kind = ""
    if p.get("kind"):
        inner = "<mark>%s</mark>" % p["kind"] if p.get("medal") else p["kind"]
        kind = '<p class="proj__kind">%s</p>' % inner
    figure = ""
    if p.get("image"):
        figure = '<a class="proj__figure" href="%s"><img src="/images/%s" alt=""></a>' % (p["url"], p["image"])
    return '<div class="proj">%s%s<h3><a href="%s">%s</a></h3><p>%s</p></div>' % (
        figure, kind, p["url"], htmllib.escape(p["title"]), p.get("excerpt", ""))


def by_category(cat):
    items = [p for p in pubs if p.get("category") == cat]
    return sorted(items, key=lambda p: str(p["date"]), reverse=True)


_, body = front_matter(read("_pages/about.html"))
body = body.replace("{% include base_path %}", "").replace("{{ base_path }}", "")
body = re.sub(r"\{\{ site\.author\.(\w+) \}\}", lambda m: str(author[m.group(1)]), body)
body = re.sub(
    r"\{% for item in site\.data\.news limit: 5 %\}.*?\{% endfor %\}",
    lambda m: "".join("<li><time>%s</time><p>%s</p></li>" % (n["date"], n["text"]) for n in news[:5]),
    body, flags=re.S)
body = re.sub(r"\{% assign accepted.*?%\}\s*\{% for post in accepted %\}.*?\{% endfor %\}",
              lambda m: "".join(pub_card(p) for p in by_category("conferences")), body, flags=re.S)
body = re.sub(r"\{% assign reviewing.*?%\}\s*\{% for post in reviewing %\}.*?\{% endfor %\}",
              lambda m: "".join(pub_card(p) for p in by_category("underreview")), body, flags=re.S)
featured = sorted([p for p in projects if p.get("featured")], key=lambda p: p["order"])
body = re.sub(r"\{% assign featured.*?%\}\s*\{% for post in featured %\}.*?\{% endfor %\}",
              lambda m: "".join(project_card(p) for p in featured), body, flags=re.S)
leftover = re.findall(r"\{[%{].*?[%}]\}", body)
if leftover:
    print("UNEXPANDED:", leftover)

layout = read("_layouts/home.html").split("---", 2)[2].replace("{% include base_path %}", "")
fragment = layout.replace("{{ content }}", body)

page = urllib.request.urlopen("https://sinaayyy.github.io/cv/", timeout=30).read().decode("utf-8")
start = page.index('<div id="main"')
end = page.index('<div class="page__footer"')
page = page[:start] + fragment + page[end:]
page = page.replace("</head>", '<link rel="stylesheet" href="/assets/css/custom.css"></head>', 1)
page = re.sub(r'(href|src)="/(?!assets/css/custom\.css|images/profile\.jpg|images/pubs/|images/portfolio/|images/logos/)', r'\1="https://sinaayyy.github.io/', page)
with open(out_path, "w", encoding="utf-8") as fh:
    fh.write(page)
print("ok", len(page))

