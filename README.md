# personal-portfolio

Source for **suchiraw.github.io/personal-portfolio**: projects, skills and writing.

All the words live in plain files. The design lives in `templates/` and `static/css/`, so editing
text never touches the layout. Every push to `main` (including Pages CMS saves) deploys the site in about a minute.

```
site.yml                    home page text, links, skills, base path
content/projects/*.md       one file per project (fields at the top, page text below)
content/projects/*.hero.html   optional custom block under a project's header (e.g. a diagram)
content/ecosystem.md        the Ecosystem page: the map of how every project fits together
content/about.md            About page: photo, headline, bio, quick facts (contact cards use site.yml links + email)
content/posts/*.md          blog posts (the Writing section appears once there is one)
static/img/                 images: screenshots, leaves, illustrations
templates/  static/css/     design
build.py                    ~150-line Python build: Markdown + YAML → HTML in _site/
```

## Editing

**In the browser or on your phone:** sign in at [app.pagescms.org](https://app.pagescms.org) with
GitHub and open this repo. "Projects", "Writing" and "Home page & settings" appear as forms
(configured in `.pages.yml`). Saving commits to `main`, and the site redeploys in about a minute.

**On GitHub:** open any file and click the pencil icon.

**In Obsidian:** open the `content/` folder as a vault and commit with the Obsidian Git plugin.

### About page

Edit `content/about.md`. Put your photo in `static/img/` (e.g. `me.jpg`) and set `photo: img/me.jpg`.
A portrait (taller than wide) photo fits best. The contact cards come from `email` and `links` in `site.yml`.

### Ecosystem page

`content/ecosystem.md` is the living map. A box in `layers:` that names a `project:` takes its title, status and link from that
project's page, so change those there. Boxes without a page set their own `name`, `status` and `url`. After an edit, bump
`updated:` and add a line under "What changed lately". `draft: true` hides the page, its menu link and every card that points to it.
The diagram's source is `tools/homelab-ecosystem.html`; `python tools/render-images.py homelab-ecosystem` redraws it.

### Adding a project

Create `content/projects/<name>.md` (copy an existing one). The fields at the top fill the
home-page card and the facts strip; each `## Heading` in the text becomes a section and a
table-of-contents entry. `Skills used` is generated from the `skills:` list and placed before
`## Lessons learned`.

Writing conventions:

- **Numbered lists** render as the numbered "lessons" style.
- **Cards:** wrap `### Title` + text blocks like this:

  ```markdown
  <div class="cards" markdown="1">

  ### First card
  Text.

  ### Second card
  Text.

  </div>
  ```
- **Tables:** a cell containing just `Done`, `Live`, `In progress`, `Nearly done`, `Next` or
  `Planned` becomes a status pill.
- **Images:** put them in `static/img/` and reference them as `img/name.png`.
- **Screenshots** (the `gallery:` list) use a tall phone frame by default. For a desktop or web
  screenshot add `style: wide` to that entry (or pick **Frame → wide** in Pages CMS): it spans the
  row, keeps its own shape and is capped at 820 px wide.
- **Card thumbnails:** smaller project cards on the home page show the project's first screenshot.
  Set `thumbnail: img/name.png` to pick a different image; with neither, a leaf placeholder shows.
- `draft: true` hides a project or post.
- **Links to your own pages** start with `/`, e.g. `[my homelab](/projects/homelab/)` — the base path is added for you.

### Writing a post

Create `content/posts/YYYY-MM-DD-title.md` with `title`, `date` and `summary` at the top. The date
prefix is dropped from the URL (`/writing/title/`). Add `project: homelab` to link the post and project
to each other. Set `thumbnail: img/name.png` to show an image on
the home page and at the top of the post (skipped if the text already includes it). Without it, the home page
uses the first image in the post.

## Preview locally

```bash
pip install -r requirements.txt
python serve.py        # open http://localhost:8000 — rebuilds on every save, refresh to see it
```

## Deploying

Automatic on every push to `main`. To redeploy without a change: Actions tab → "Deploy to GitHub Pages" → Run workflow.

## Custom domain later

Add the domain under Settings → Pages, then set `base_url: ""` in `site.yml`.
