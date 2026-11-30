# personal-portfolio

Source for **suchiraw.github.io/personal-portfolio**: projects, skills and writing.

All the words live in plain files. The design lives in `templates/` and `static/css/`, so editing
text never touches the layout. Every push to `main` rebuilds and deploys the site in about a minute.

```
site.yml                    home page text, links, skills, base path
content/projects/*.md       one file per project (fields at the top, page text below)
content/projects/*.hero.html   optional custom block under a project's header (e.g. a diagram)
content/posts/*.md          blog posts (the Writing section appears once there is one)
static/img/                 images: screenshots, leaves, illustrations
templates/  static/css/     design
build.py                    ~150-line Python build: Markdown + YAML → HTML in _site/
```

## Editing

**In the browser or on your phone:** sign in at [app.pagescms.org](https://app.pagescms.org) with
GitHub and open this repo. "Projects", "Writing" and "Home page & settings" appear as forms
(configured in `.pages.yml`). Saving commits to `main`, and the site redeploys.

**On GitHub:** open any file and click the pencil icon.

**In Obsidian:** open the `content/` folder as a vault and commit with the Obsidian Git plugin.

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
- `draft: true` hides a project or post.

## Preview locally

```bash
pip install -r requirements.txt
BASE_URL= python build.py
python -m http.server -d _site 8000   # open http://localhost:8000
```

## Custom domain later

Add the domain under Settings → Pages, then set `base_url: ""` in `site.yml`.
