# Atom Array Group@IOP | Chen Lab — website

Live at <https://chengphysics.github.io/Group-Website/>

A static research-group homepage in plain HTML, CSS and JavaScript.
No build step, no dependencies, no framework — edit a file, save, refresh.

Design derived from the [QSLab / DONQUISHOT group site](https://rydberg.csic.es/):
Chinese-red accent on deep-navy ink, Inter body text with Plus Jakarta Sans headings,
flat hairline borders, generous whitespace, a single-column reading width.

---

## 1. What is in here

```
.
├── index.html              Home  ->  served at  /
├── people/index.html       People      ->  served at  /people/
├── publications/index.html Publications ->  served at  /publications/
├── news/index.html         News        ->  served at  /news/
├── join/index.html         Join us     ->  served at  /join/
├── assets/
│   ├── style.css           The whole design system — the only file for styling
│   └── main.js             Mobile nav toggle + sticky-header hairline (~40 lines)
├── icon.svg                Favicon
├── robots.txt              Search-engine rules
├── sitemap.xml             Page list for search engines
├── .nojekyll               Tells GitHub Pages to serve files as-is
├── .github/workflows/
│   └── deploy-pages.yml    Automatic deployment on every push to `main`
└── README.md               This file
```

Each page lives in its own directory as `index.html`, so the public URLs have
no `.html` on the end — `/publications/` rather than `/publications.html`.
This is the standard static-site approach and needs no server configuration.

There is no `package.json` and nothing to install. Open `index.html` in a
browser and it works.

### Why the pages are in directories

The reference site (`rydberg.csic.es`) runs WordPress, which rewrites URLs on
the server so `/publications/` maps to a database record. GitHub Pages is a
plain static file host: there is no PHP and no rewrite engine, so it cannot
strip an extension from a real filename. Putting each page in a directory with
an `index.html` is the one way to get the same clean URLs, and it is what
GitHub Pages is designed to serve.

**The catch:** subpages sit one level deeper, so their relative paths start
with `../`. If you edit a page inside `people/`, `publications/`, `news/` or
`join/`, remember that:

| Reference | Home page | Subpages |
| --- | --- | --- |
| Stylesheet | `assets/style.css` | `../assets/style.css` |
| Favicon | `icon.svg` | `../icon.svg` |
| Another page | `people/` | `../people/` |
| This site's home | `./` | `../` |

---

## 2. Preview locally

Just double-click `index.html`.

If you want a real web server (recommended, so that `./` paths behave exactly
as they will on GitHub Pages), run one of these inside this folder:

```bash
python -m http.server 8000          # Python 3
npx serve .                         # Node.js
php -S localhost:8000               # PHP
```

Then open <http://localhost:8000>.

---

## 3. Make it yours

Work through this list once and the site is done.

### 3.1 Group identity — already filled in

The placeholder text has already been replaced with the real details:
group name, PI name, institute, email (`cheng.chen@iphy.ac.cn`) and the
Institute of Physics address are live across all four pages. See §3.7 for
what still needs your attention.

### 3.2 Add your photo and other images

Create an `img/` folder and drop your files in it. The pages currently expect:

```
img/chen.jpg                portrait of the PI           (4:5 crops best, e.g. 800×1000)
img/people/postdoc.jpg      portrait of a postdoc        (3:4)
img/people/phd1.jpg         portrait of a PhD student    (3:4)
img/people/phd2.jpg
img/people/master1.jpg
img/people/intern1.jpg
img/news/fci.png            screenshot for a news item
img/news/spin.png
img/news/antiferromagnet.png
```

Then replace the placeholder block in `people/index.html`:

```html
<div class="member__photo member__photo--placeholder">img/people/postdoc.jpg</div>
```

with a real image — note the `../` because the page sits one level down:

```html
<img class="member__photo" src="../img/people/postdoc.jpg" alt="Portrait of Jane Doe">
```

Always keep the `alt` text — it is what screen readers announce, and it is
what shows if the image fails to load. The card portraits are 3:4; the PI's
portrait is 4:5.

### 3.2b Adding a person, or a new category

`people/index.html` is organised by category. Each category is one heading
plus one grid:

```html
<h2 class="cat">PhD students</h2>
<div class="people-grid">

  <article class="member">
    <img class="member__photo" src="../img/people/jane.jpg" alt="Portrait of Jane Doe">
    <div>
      <h3 class="member__name"><span class="member__degree">Dr.</span> Jane Doe</h3>
      <p class="member__role">PhD · since 2025</p>
      <p class="tags"><span class="tag">Spin squeezing</span></p>
      <p class="member__note">One line about what she works on.</p>
      <p class="member__links"><a href="mailto:jane@iphy.ac.cn">Email</a></p>
    </div>
  </article>

</div>
```

- **Add a person** — copy one whole `<article class="member">` block into the
  right category's grid.
- **Add a category** — copy an `<h2 class="cat">` line plus its
  `<div class="people-grid">…</div>` wrapper.
- **Delete a category** — remove the heading *and* its grid. An empty heading
  looks worse than no heading.
- The layout is `repeat(auto-fill, minmax(270px, 1fr))`, so it reflows by
  itself: 4 cards per row on a wide screen, 2 on a tablet, 1 on a phone.
  You never need to say how many go in a row.
- `<span class="member__degree">` is optional — use it for `Dr.` / `Prof.`
  and it is rendered in muted grey before the name.
- `<p class="tags">` and `<p class="member__links">` are both optional; drop
  whichever you do not need.

The PI is deliberately **not** a card: he gets a full-width profile with the
education and career table, because that is the entry visitors actually read.

Always keep the `alt` text — it is what screen readers announce, and it is
what shows if the image fails to load.

### 3.2c Preparing portrait photos

Photos straight from a camera are far larger than the page can use: the card
frame is 96x128 CSS pixels, so a 1989x2188 original is roughly 350x more
resolution than anything a visitor will see. Two helper scripts live in
`tools/`:

```
tools/crop_people.py    crop every photo in img/people/ to 3:4 and compress it
tools/preview.py        print an image as ASCII, to check framing without a GUI
```

Both need Pillow, which is not installed system-wide (pip cannot reach PyPI from
some restricted environments). Either install it normally —

```powershell
python -m pip install Pillow
```

— or, if pip is blocked, download the wheel with Node and unpack it:

```powershell
# adjust the filename to match your Python version (cp314 = Python 3.14)
node -e "fetch('https://pypi.org/pypi/Pillow/json').then(r=>r.json()).then(j=>{const u=j.urls.find(x=>/cp314-cp314-win_amd64\.whl$/.test(x.filename));return fetch(u.url)}).then(r=>r.arrayBuffer()).then(b=>require('fs').writeFileSync('.wheels/pillow.zip',Buffer.from(b)))"
Expand-Archive .wheels/pillow.zip .pillibs -Force
```

Then run it with `PYTHONPATH` pointing at that folder:

```powershell
$env:PYTHONPATH = "$PWD\.pillibs"
python tools/crop_people.py            # writes to img/people/_new/
python tools/crop_people.py --dry       # report only, writes nothing
```

**The script writes to `img/people/_new/` and never overwrites its input.**
That is deliberate: running a crop in place twice silently crops the already
cropped file, which ruins the framing. Check `_new/` (with `tools/preview.py`
if you have no image viewer), then copy over:

```powershell
Copy-Item "img/people/_new\*" "img/people\" -Force
```

Targets: `320x427` (3:4) at quality 82, which is about 2x the largest size the
card ever renders. The crop is centred, matching what the browser's
`object-fit: cover` was doing anyway — so the framing does not change, only the
file size. Set `--focus 0.3` to bias the crop upwards if a subject's head sits
high in the frame.

---

### 3.3 Put a real photo behind the hero

In `assets/style.css`, find the `.hero` rule and set your own background.
The overlay gradient keeps white text readable, so leave it in place:

```css
.hero {
  background-image:
    var(--color-hero-overlay),          /* keep this line */
    url("../img/hero.jpg");             /* add this line — path is relative to CSS */
  background-size: cover;
  background-position: center;
}
```

A wide lab photo (2000×1000 or larger, under ~400 KB) works well. Compress it
with [squoosh.app](https://squoosh.app) before committing.

### 3.4 Add or remove a page

To add a page, copy the closest existing file, change the content inside
`<main>`, and then **add the link to the `<nav>` block in every `.html` file**.
The nav is duplicated in each page on purpose — it keeps the site dependency-free.

Mark the current page in its own nav with `aria-current="page"`, and remove
that attribute from the others:

```html
<nav class="nav" id="site-nav" aria-label="Main">
  <a href="./">Research</a>
  <a href="people.html">People</a>
  <a href="publications.html" aria-current="page">Publications</a>
  <a href="join.html">Join us</a>
</nav>
```

`./` means "this folder's index", so the home link works both locally and on
GitHub Pages without any configuration.

### 3.5 Re-brand the colours

Open `assets/style.css`. The first section defines the entire palette:

```css
:root {
  --color-accent:      #b3242b;   /* deep crimson: links, rules, highlights */
  --color-accent-dark: #8f1c22;   /* link hover + announcement strip        */
  --color-accent-soft: #f7e9ea;   /* tinted panels                          */
  --color-ink:         #0f172a;   /* headings                               */
  --color-body:        #4a4a4a;   /* paragraph text                         */
  --color-bg-alt:      #fafafa;   /* alternating band grey                  */
}
```

Change `--color-accent` and the whole site re-brands: buttons, underlines,
publication rules, the eyebrow labels. Keep to one accent colour — that
restraint is what makes the design look calm.

**Two reds, on purpose.** `--color-accent` is the main red, used for text,
rules and button hovers. `--color-accent-dark` is a darker shade used wherever
white text sits *on* the colour (the announcement strip) and for link hover
states.

**If the red feels too harsh, lower the saturation rather than the lightness.**
A bright primary red reads as loud mainly because it is highly saturated. This
palette deliberately sits at 67% saturation instead of the ~83% a "Chinese
red" such as `#cf1322` uses, which calms it without losing the colour — and
contrast went *up* (5.6:1 → 6.6:1) rather than down.

Rough guide for picking your own:

| Colour | Feel | Contrast on white |
| --- | --- | --- |
| `#cf1322` | bright, alert-like — too loud for a calm layout | 5.6:1 |
| `#b3242b` | **current**: deep crimson, still clearly red | 6.6:1 |
| `#a8322a` | brick, slightly warm/orange, good against navy | 6.7:1 |
| `#8e2430` | burgundy, purple-leaning, formal | 8.6:1 |
| `#8c1d1d` | maroon, almost no orange, most sober | 9.1:1 |

Anything lighter than about 4.5:1 fails WCAG AA, and because the announcement
strip puts white text *on* the accent colour, a too-light red makes that line
unreadable. Check a candidate with any contrast checker before committing it.

### 3.6 Making the publication list bigger or smaller

Three tokens in `:root` control the whole paper list:

```css
--pub-title:    1.1875rem;   /* paper title            (19px) */
--pub-meta:     1.0625rem;   /* authors + journal line (17px) */
--pub-link:     0.9375rem;   /* [arXiv] pill           (15px) */
```

Raise `--pub-meta` if long author lists still feel cramped — it is currently
the same size as body text on purpose. Nothing else needs editing.

### 3.7 Where the design decisions live

If you want to adjust the feel rather than the colour:

| Token | Controls |
| --- | --- |
| `--container` | max page width (currently `1200px`) |
| `--container-narrow` | reading width for long text (`780px`) |
| `--header-h` | header height, also sets scroll anchor offset |
| `--radius` / `--radius-pill` | corner rounding |
| `--gutter` | left/right page padding, fluid on small screens |

---

### 3.8 Adding a publication

Each entry in `publications.html` is one `<li class="pub">` block. Copy an
existing one and edit the three parts — keep the classes, change the text:

```html
<li class="pub">
  <p class="pub__title">Paper title goes here</p>
  <p class="pub__authors">First Author<sup>*</sup>, Second Author, <strong>Cheng Chen</strong><sup>*†</sup>, Last Author<sup>†</sup></p>
  <p class="pub__venue"><a href="https://doi.org/10.1103/PhysRevLett.119.203402" target="_blank" rel="noopener"><em>Physical Review Letters</em> <strong>119</strong>, 203402 (2017)</a>. <a class="pub__arxiv" href="https://arxiv.org/abs/2002.11906" target="_blank" rel="noopener">[arXiv]</a></p>
</li>
```

Four conventions the page follows:

- **Full author names**, not initials. The PI's name is wrapped in
  `<strong>` so it stands out in long author lists.
- **Markers sit in `<sup>`** directly after the name: `*` = equal
  contribution, `†` = corresponding author. Write `*†` for both. The legend
  at the top of the page explains them.
- **The journal citation is the link** to the published paper (`doi.org/...`),
  underlined so it reads as clickable. **`[arXiv]` follows it after a full
  stop**, on the same line.
- **Preprint-only papers** have no journal citation. Show the identifier
  itself as the link, and omit `[arXiv]`:

  ```html
  <p class="pub__venue"><a href="https://doi.org/10.48550/arXiv.2608.23711" target="_blank" rel="noopener">arXiv: 2608.23711</a></p>
  ```

Year groups are plain `<h2 class="pub-year">` headings. To add a paper to an
existing year, put it inside that year's `<ul class="pub-list">`. To start a
new year, copy the heading plus `<ul class="pub-list">…</ul>` pair, and give
the heading `style="margin-top:2.25rem"` (the first year group must not have it).

The list is set to the full container width, because long author lists read
badly in a narrow column. Row spacing is `padding-block: 0.85rem` on `.pub`
in `assets/style.css` if you want it looser or tighter.

---

### 3.9 What is done, and what still needs you

**Already filled in with your real details.** Verify these against your own
records, since they were transcribed from the Institute of Physics profile page:

- Group name, PI name, institute, email, postal address.
- The full 13-paper publication list on `publications.html`. Author lists came
  from CrossRef (for journal articles) and the arXiv API (for preprints);
  every journal DOI and arXiv identifier was verified to point at the paper it
  claims to.
- The `*` (equal contribution) and `†` (corresponding author) markers, taken
  from your IOP profile page. **These cannot be fetched automatically** — no
  bibliographic API carries them — so when you add a paper you must set them
  yourself.
- The PI entry on `people.html` (career history, education, collaborators).
- Open positions on `join.html`, based on your profile's recruitment text.
- The News page, built from the dated results in your profile.

**Still needs you:**

1. **Photos.** There are none yet — `people.html` shows dashed placeholder
   boxes. See §3.2. A portrait of the PI matters most.
2. **Group members.** The non-PI entries on `people.html` are invented
   placeholders. Replace or delete them.
3. **One author list differs from the published version.** For the 2024 PRL on
   arbitrary local controls, your profile lists 11 authors while CrossRef's
   record of the published paper lists 12 (it adds Yuki Torii Chew, between
   Bastien Gély and Daniel Barredo). I followed your profile and wrote 12.
   Check which is right and correct the entry if needed.
4. **Scholar / ORCID links.** The footer and PI links point at the bare
   `scholar.google.com` and `orcid.org` homepages. Replace with your own
   profile URLs, or delete those two links.
5. **arXiv author link.** `https://arxiv.org/a/chen_c_1` is a guess at your
   arXiv author ID. Check it; if wrong, use your real one or delete it.
6. **Directions.** The "Getting here" paragraph on `join.html` is a
   placeholder.
6. **Hero background.** Currently a CSS gradient. Add a lab photo per §3.3.

---

## 4. First-time Git setup

Install [Git](https://git-scm.com/downloads) if you have not already. Then, in
this folder:

```bash
git init -b main
git add .
git commit -m "Initial commit: group website"
```

Tell Git who you are if this is a fresh machine:

```bash
git config --global user.name  "Your Name"
git config --global user.email "your.name@university.edu"
```

---

## 5. Publish on GitHub Pages

You need a free [GitHub](https://github.com) account.

### Step 1 — Create an empty repository

1. Go to <https://github.com/new>.
2. **Repository name**: `group-website` (any name; it becomes part of your URL).
3. **Visibility**: Public. *GitHub Pages for private repositories requires a
   paid plan — on the free tier the site must be public.*
4. Do **not** tick "Add a README file", "Add .gitignore" or "Choose a license" —
   you already have these locally, and creating them here causes a conflict.
5. Click **Create repository**.

### Step 2 — Connect your local folder and push

On the new repository page GitHub shows a "…or push an existing repository"
block. Copy the two commands that match your setup, or use these — replacing
`USERNAME` with your GitHub username:

```bash
git remote add origin https://github.com/USERNAME/group-website.git
git push -u origin main
```

A browser window will ask you to authenticate. Sign in and approve.

> **Authentication note.** GitHub does not accept your account password for
> Git over HTTPS. Let Git Credential Manager handle it via the browser popup
> (the default on Windows and macOS). If you are asked for a password in a
> terminal, create a Personal Access Token at
> <https://github.com/settings/tokens> (scope: `repo`) and paste that instead.

### Step 3 — Turn on GitHub Pages

1. In your repository, click **Settings** (top bar).
2. In the left sidebar, click **Pages**.
3. Under **Build and deployment → Source**, choose **GitHub Actions**.

That is all. The included workflow `.github/workflows/deploy-pages.yml` runs on
every push to `main` and publishes the site.

### Step 4 — Watch the first deployment

1. Click the **Actions** tab.
2. You will see a run named after your commit message. It takes about 30 seconds.
3. When it shows a green tick, open the run and read the **deploy** step — it
   prints your live URL, or find it under **Settings → Pages**.

Your site is live at:

```
https://USERNAME.github.io/group-website/
```

### Step 5 — Later updates

Every future change is three commands:

```bash
git add .
git commit -m "Add new publication"
git push
```

Wait ~30 seconds and refresh the page. To edit without touching a terminal, use
the pencil icon on any file in the GitHub web interface — that also triggers a
redeploy.

### Step 6 — Fix the placeholder URLs

Once you know your real URL, replace `USERNAME` and `REPOSITORY` in:

- `index.html` — the `<link rel="canonical">` and `og:url` tags
- `people.html`, `publications.html`, `join.html` — the `<link rel="canonical">` tags
- `sitemap.xml` — all four `<loc>` entries
- `robots.txt` — the `Sitemap:` line

These do not affect how the site looks; they control how search engines and
social-media link previews treat it.

---

## 6. Optional: your own domain

If you own `yourgroup.org`:

1. **Settings → Pages → Custom domain**, enter the domain, click Save.
   GitHub adds a `CNAME` file to your repository.
2. At your DNS provider, add these records:

   | Type | Name | Value |
   | --- | --- | --- |
   | `A` | `@` | `185.199.108.153` |
   | `A` | `@` | `185.199.109.153` |
   | `A` | `@` | `185.199.110.153` |
   | `A` | `@` | `185.199.111.153` |
   | `CNAME` | `www` | `USERNAME.github.io` |

   To also point a subdomain like `group.yourgroup.org`, use a `CNAME` record
   instead of the four `A` records.
3. Wait for DNS to propagate (minutes to a few hours), then tick
   **Enforce HTTPS**. GitHub provisions the certificate automatically.

---

## 7. Search engines

Once live, submit your site so it gets indexed:

- **Google**: [Search Console](https://search.google.com/search-console) → add
  your URL as a property → submit `sitemap.xml`.
- **Bing**: [Bing Webmaster Tools](https://www.bing.com/webmasters).

---

## 8. Keeping it clean

- **Compress images before committing.** Anything over ~500 KB will make the
  page feel slow. [squoosh.app](https://squoosh.app) is free and browser-based.
- **Delete what you do not need.** An empty "News" section or a placeholder
  collaborator list looks worse than no section at all.
- **Update `lastmod` in `sitemap.xml`** and the "Last updated" line in the
  footer when you make real content changes.
- **Commit little and often.** Each push is a deployment; a broken push is
  easy to `git revert` if the changes are small.

---

## 9. Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| 404 at the Pages URL | Pages source is not set to **GitHub Actions**, or the workflow failed. Check the **Actions** tab. |
| Styling missing, page unstyled | The `assets/` folder was not committed. Run `git status` — it should show `assets/style.css` as tracked. |
| Actions run fails at "Deploy" | **Settings → Pages → Source** must be **GitHub Actions**; also confirm the repo is public on the free tier. |
| Large images appear as broken links on Pages but work locally | Filenames are case-sensitive on GitHub's Linux servers. `IMG/Pi.JPG` ≠ `img/pi.jpg`. Rename to all-lowercase, no spaces. |
| Mobile menu will not open | `assets/main.js` failed to load. Check the path in the `<script src>` tag. |
| Fonts look like Times New Roman | Google Fonts is blocked on your network; the site falls back to system fonts by design. |
| Blue "Deploy to GitHub Pages" banner in Actions | Harmless — it is GitHub's suggestion for a Jekyll build, which this site does not need. |

---

## 10. License

The template files are yours to use, modify and publish without attribution.
Replace this section with whatever license you want for your own content —
typically something like CC BY 4.0 for text and images.
