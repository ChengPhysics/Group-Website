# News page screenshots

Drop your screenshots in this folder. The News page looks for these three
filenames (you can rename them, just keep the `src="…"` in `news/index.html`
in step):

| File | Shows | Suggested source |
| --- | --- | --- |
| `fci.jpg` | the fractional-Chern-insulator preprint | screenshot of <https://arxiv.org/abs/2611.35057> |
| `spin.jpg` | the electron-spin-interaction preprint | screenshot of <https://arxiv.org/abs/2608.23711> |
| `antiferromagnet.jpg` | the *Nature* paper | screenshot of <https://www.nature.com/articles/s41586-025-09377-1> |

## Taking the screenshots

1. Open the page in your browser.
2. Capture the region you want:
   - **Windows**: `Win + Shift + S` (Snipping Tool) — drag a box.
   - **macOS**: `Cmd + Shift + 4` — drag a box.
   - **Firefox / Chrome**: right-click the page → *Take Screenshot* (Firefox),
     or DevTools → `Ctrl+Shift+P` → "Capture screenshot".
3. Save into this folder.

Good regions to capture: the title block plus abstract, or the figure and
caption. Something with a recognisable heading reads better than a wall of
text — the picture is only about 130 px wide on a laptop, so fine print will
not be legible. Treat it as a visual cue, not as text to be read.

## Before committing

- **Crop tightly** to the interesting part, then **compress**. Anything over
  ~200 KB is too heavy for a page thumbnail; <https://squoosh.app> is free and
  runs in the browser. Target roughly 800 × 600 px.
- **Filenames must be lowercase** with no spaces. GitHub's servers are
  case-sensitive, so `Fig1.JPG` will 404 where `fig1.jpg` works.
- **Keep the `alt` text** on each `<img>`. It is what screen readers announce.

## How to wire one up

In `news/index.html`, replace the placeholder `<div>` with a link and an image:

```html
<a class="news-item__figure" href="https://arxiv.org/abs/2611.35057">
  <img src="../img/news/fci.jpg" alt="Screenshot of the arXiv abstract page">
</a>
```

The `../` is needed because `news/index.html` sits one directory below the
repository root.
