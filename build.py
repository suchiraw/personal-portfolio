"""Build the site: Markdown + YAML in content/ and site.yml  ->  static HTML in _site/.

    python build.py                 # base path from site.yml (for GitHub Pages)
    BASE_URL= python build.py       # base path "" (for previewing locally)
    python -m http.server -d _site  # then open http://localhost:8000
"""
import hashlib
import os
import re
import shutil
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

ROOT = Path(__file__).parent
OUT = ROOT / "_site"
STATUS_CLASSES = {"done": "done", "live": "done", "nearly done": "active",
                  "in progress": "active", "next": "next", "planned": "planned"}


def read_md(path):
    """Split a Markdown file into (front matter dict, body text)."""
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    return meta, body.strip()


LIST_ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+")


def normalize_lists(body):
    """Accept lists the way Obsidian writes them: no blank line before the list,
    and tab or 2-space indents for sub-items (Python-Markdown wants 4)."""
    out, prev_is_item, prev_blank = [], False, True
    for line in body.split("\n"):
        line = line.replace("\t", "    ")
        m = LIST_ITEM.match(line)
        if m:
            indent = len(m.group(1))
            if indent and indent % 4:            # 2- or 3-space levels -> 4 per level
                level = round(indent / 2) if indent % 2 == 0 else round(indent / 3)
                line = " " * (4 * level) + line.lstrip()
            if not prev_is_item and not prev_blank and indent == 0:
                out.append("")                   # blank line before a list
            prev_is_item = True
        elif line.strip() == "":
            prev_is_item = False if not prev_is_item else prev_is_item
        elif not line.startswith("    "):
            prev_is_item = False
        prev_blank = line.strip() == ""
        out.append(line)
    return "\n".join(out)


def render_md(body):
    body = normalize_lists(body)
    md = markdown.Markdown(extensions=["toc", "md_in_html", "tables", "attr_list", "fenced_code"],
                           extension_configs={"toc": {"permalink": False}})
    html = md.convert(body)
    toc = [(t["id"], t["name"]) for t in md.toc_tokens]  # top-level (##) headings
    return html, toc


def enhance(html, sections=True):
    """Small conventions on top of plain Markdown (see README)."""
    # Images linked the Obsidian way (../../static/img/x.png) -> img/x.png
    html = re.sub(r'src="(?:\.\./)*static/img/', 'src="img/', html)
    # <div class="cards"> ... ### Title / text ... </div>  ->  one card per ### heading
    def cards(m):
        parts = re.split(r"(?=<h3)", m.group(2))
        inner = "".join(f'<div class="card">{p.strip()}</div>' for p in parts if p.strip())
        return f'<div class="cards">{inner}</div>'
    html = re.sub(r'<div class="cards">(\s*)(.*?)</div>', cards, html, flags=re.S)

    # Known status words in table cells become pills
    def pill(m):
        word = m.group(1).strip()
        cls = STATUS_CLASSES.get(word.lower())
        return f'<td><span class="pill pill--{cls}">{word}</span></td>' if cls else m.group(0)
    html = re.sub(r"<td>([^<]{2,20})</td>", pill, html)

    if not sections:
        return html

    # Wrap each ## heading and what follows it in a <section>
    chunks = re.split(r"(?=<h2)", html)
    out = []
    for c in chunks:
        if c.startswith("<h2"):
            sid = re.search(r'id="([^"]+)"', c)
            out.append(f'<section class="prose-section" id="{sid.group(1) if sid else ""}">{c}</section>')
        elif c.strip():
            out.append(f'<div class="prose-intro">{c}</div>')
    return "\n".join(out)


def skills_section(skills):
    chips = "".join(f'<li>{s}</li>' for s in skills)
    return (f'<section class="prose-section" id="skills-used"><h2>Skills used</h2>'
            f'<ul class="chips">{chips}</ul></section>')


def load_projects():
    projects = []
    for path in sorted((ROOT / "content/projects").glob("*.md")):
        meta, body = read_md(path)
        if meta.get("draft"):
            continue
        slug = path.stem
        html, toc = render_md(body)
        html = enhance(html)
        if meta.get("skills"):
            sec = skills_section(meta["skills"])
            marker = '<section class="prose-section" id="lessons-learned">'
            html = html.replace(marker, sec + marker) if marker in html else html + sec
            ids = [t[0] for t in toc]
            pos = ids.index("lessons-learned") if "lessons-learned" in ids else len(toc)
            toc.insert(pos, ("skills-used", "Skills used"))
        hero = ROOT / "content/projects" / f"{slug}.hero.html"
        date = meta.get("date")
        meta.update(slug=slug, html=html, toc=toc,
                    date_label=f"{date:%B} {date.day}, {date.year}" if hasattr(date, "strftime") else (date or ""),
                    date_short=f"{date:%b} {date.day}, {date.year}" if hasattr(date, "strftime") else (date or ""),
                    hero_html=hero.read_text(encoding="utf-8") if hero.exists() else "",
                    status_class=STATUS_CLASSES.get(str(meta.get("status", "")).lower(), "planned"))
        projects.append(meta)
    projects.sort(key=lambda p: p.get("order", 99))
    for i, p in enumerate(projects):
        p["number"] = f"{i + 1:02d}"
        p["prev"] = projects[i - 1] if i > 0 else None
        p["next"] = projects[i + 1] if i + 1 < len(projects) else None
    return projects


def load_posts():
    posts = []
    for path in sorted((ROOT / "content/posts").glob("*.md")):
        meta, body = read_md(path)
        if meta.get("draft"):
            continue
        html, _ = render_md(body)
        html = enhance(html, sections=False)
        first_img = re.search(r'<img[^>]+src="([^"]+)"', html)
        thumb = meta.get("thumbnail") or (first_img.group(1) if first_img else "")
        date = meta.get("date")
        meta.update(slug=re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem), html=html,
                    thumb=thumb,
                    date_label=f"{date:%B} {date.day}, {date.year}" if hasattr(date, "strftime") else (date or ""))
        posts.append(meta)
    posts.sort(key=lambda p: str(p.get("date", "")), reverse=True)
    return posts


def load_ecosystem(by_slug):
    """The living map (content/ecosystem.md). Items that name a project take its title and status from that project's page."""
    path = ROOT / "content/ecosystem.md"
    if not path.exists():
        return None
    eco, body = read_md(path)
    if eco.get("draft"):
        return None
    html, eco["toc"] = render_md(body)
    eco["html"] = enhance(html)
    d = eco.get("updated")
    eco["updated_label"] = f"{d:%B} {d.day}, {d.year}" if hasattr(d, "strftime") else (d or "")
    for layer in eco.get("layers") or []:
        shown = []
        for item in layer.get("items") or []:
            if item.get("project"):
                p = by_slug.get(item["project"])
                if not p:            # hidden or misspelled project: leave it off the map
                    print(f"ecosystem: no published project '{item['project']}', skipped")
                    continue
                p["in_ecosystem"] = True
                item = {"name": p["title"], "status": p.get("status"), **item, "href": f"/projects/{p['slug']}/"}
            else:
                item = {**item, "href": item.get("url")}
            item["status_class"] = STATUS_CLASSES.get(str(item.get("status") or "").strip().lower(), "planned")
            shown.append(item)
        layer["items"] = shown
    return eco


def main():
    site = yaml.safe_load((ROOT / "site.yml").read_text(encoding="utf-8"))
    base = os.environ.get("BASE_URL", site.get("base_url", "")).rstrip("/")
    projects, posts = load_projects(), load_posts()
    by_slug = {p["slug"]: p for p in projects}
    for post in posts:
        post["project_ref"] = by_slug.get(post.get("project"))
    for p in projects:
        p["posts"] = [post for post in posts if post.get("project") == p["slug"]]
    eco = load_ecosystem(by_slug)
    if not eco:   # while the Ecosystem page is hidden, so are the cards that link to it
        for page in projects + posts:
            page["html"] = re.sub(r'(<p>)?<a class="callout" href="/ecosystem/".*?</a>(</p>)?', "", page["html"], flags=re.S)
    about = None
    about_path = ROOT / "content/about.md"
    if about_path.exists():
        about, body = read_md(about_path)
        about["html"], _ = render_md(body)

    env = Environment(loader=FileSystemLoader(ROOT / "templates"),
                      autoescape=select_autoescape(["html"]))
    env.filters["md"] = lambda text: Markup(markdown.markdown(str(text or "")))
    # Cache-buster: the stylesheet URL changes whenever its contents do, so browsers never pair new pages with old CSS.
    css_version = hashlib.sha1((ROOT / "static/css/site.css").read_bytes()).hexdigest()[:8]
    ctx = dict(site=site, base=base, projects=projects, posts=posts, css_version=css_version, eco=eco)

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)

    def write(rel, template, **extra):
        dest = OUT / rel / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(env.get_template(template).render(**ctx, **extra), encoding="utf-8")

    write("", "home.html")
    for p in projects:
        write(f"projects/{p['slug']}", "project.html", project=p, section="projects")
    for p in posts:
        write(f"writing/{p['slug']}", "post.html", post=p, section="writing")
    if eco:
        write("ecosystem", "ecosystem.html", section="ecosystem")
    if about:
        write("about", "about.html", about=about, section="about")
    (OUT / ".nojekyll").touch()
    print(f"Built {len(projects)} projects, {len(posts)} posts{', about' if about else ''}{', ecosystem' if eco else ''} -> {OUT} (base '{base}')")


if __name__ == "__main__":
    main()
