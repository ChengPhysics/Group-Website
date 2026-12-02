# Rydberg Atom Arrays Group — website

Live at <https://chengphysics.github.io/Group-Website/>

A static research-group homepage in plain HTML, CSS and JavaScript.
No build step, no dependencies, no framework — edit a file, save, refresh.

Design derived from the [QSLab / DONQUISHOT group site](https://rydberg.csic.es/):
deep-red accent on deep-navy ink, Inter body text with Plus Jakarta Sans headings,
flat hairline borders, generous whitespace, a single-column reading width.

---

## 1. What is in here

```
.
├── index.html            Home: hero, about, research, highlights, selected papers
├── people.html           PI, group members, students, collaborators
├── publications.html     Papers grouped by year, plus software & data
├── join.html             Open positions, how to apply, how to find us
├── assets/
│   ├── style.css         The whole design system — the only file you need for styling
│   └── main.js           Mobile nav toggle + sticky-header hairline (~40 lines)
├── robots.txt            Search-engine rules
├── sitemap.xml           Page list for search engines
├── .nojekyll             Tells GitHub Pages to serve files as-is
├── .github/workflows/
│   └── deploy-pages.yml  Automatic deployment on every push to `main`
└── README.md             This file
```

There is no `package.json` and nothing to install. Open `index.html` in a
browser and it works.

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
img/chen.jpg        portrait of the PI        (4:5 ratio crops best, e.g. 800×1000)
img/postdoc.jpg     portrait of a postdoc
img/phd1.jpg        portrait of a student
img/phd2.jpg
```

Then replace the placeholder blocks in `people.html`. Find this line:

```html
<div class="person__photo person__photo--placeholder">img/chen.jpg</div>
```

and replace it with:

```html
<img class="person__photo" src="img/chen.jpg" alt="Portrait of Prof. Cheng Chen">
```

Always keep the `alt` text — it is what screen readers announce, and it is
what shows if the image fails to load.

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
  --color-accent:      #c0392b;   /* links, rules, highlights  */
  --color-accent-dark: #96281b;   /* link hover                */
  --color-accent-soft: #f6ece9;   /* tinted panels             */
  --color-ink:         #0f172a;   /* headings                  */
  --color-body:        #4a4a4a;   /* paragraph text            */
  --color-bg-alt:      #fafafa;   /* alternating band grey     */
}
```

Change `--color-accent` and the whole site re-brands: buttons, underlines,
the announcement strip, publication rules, the eyebrow labels. Keep to one
accent colour — that restraint is what makes the design look calm.

**Keep the accent dark enough.** Anything lighter than roughly 4.5:1
contrast against white will fail WCAG AA. The announcement strip in
particular puts white text *on* the accent colour, so a light accent makes
that line unreadable — the original gold `#dca54a` scored only 2.2:1.
Check a candidate with any contrast checker before committing it.

### 3.6 Where the design decisions live

If you want to adjust the feel rather than the colour:

| Token | Controls |
| --- | --- |
| `--container` | max page width (currently `1200px`) |
| `--container-narrow` | reading width for long text (`780px`) |
| `--header-h` | header height, also sets scroll anchor offset |
| `--radius` / `--radius-pill` | corner rounding |
| `--gutter` | left/right page padding, fluid on small screens |

---

## 3.7 What is done, and what still needs you

**Already filled in with your real details.** Verify these against your own
records, since they were transcribed from the Institute of Physics profile page:

- Group name, PI name, institute, email, postal address.
- The full 14-paper publication list on `publications.html`, with journal and
  arXiv links. Every link was checked against CrossRef / the arXiv API and
  confirmed to point at the paper it claims to.
- The PI entry on `people.html` (career history, education, collaborators).
- Open positions on `join.html`, based on your profile's recruitment text.

**Still needs you:**

1. **Photos.** There are none yet — `people.html` shows dashed placeholder
   boxes. See §3.2. A portrait of the PI matters most.
2. **Group members.** The non-PI entries on `people.html` are invented
   placeholders. Replace or delete them.
3. **Scholar / ORCID links.** The footer and PI links point at the bare
   `scholar.google.com` and `orcid.org` homepages. Replace with your own
   profile URLs, or delete those two links.
4. **arXiv author link.** `https://arxiv.org/a/chen_c_1` is a guess at your
   arXiv author ID. Check it; if wrong, use your real one or delete it.
5. **Directions.** The "Getting here" paragraph on `join.html` is a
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
