# JJKM Ventures website

Static website for JJKM Ventures LLP. Plain HTML, CSS and JavaScript with no frameworks, so it can be hosted anywhere.

## Preview locally

The pages use folder URLs (for example `/services/`), so open them through a local server rather than by double-clicking `index.html`:

```
cd website
python _build/serve.py .
```

Then open http://127.0.0.1:8766/ in a browser. On Windows you can also double-click `preview.bat`.

## Edit content

- All page text (positioning, services, industries, advisory approach, 4PL model, FAQ) is in `_build/content.py`. It follows the client's proposed copy in `_source/JJJM Website inputs.docx`; lines marked `TODO(client)` still need the client's input.
- Page layouts are in `_build/build.py`. The animated diagram on each service page is in `_build/viz.py` (chosen by each service's `viz` key).
- Retired URLs from the old site redirect to their closest page; the list is `REDIRECTS` in `content.py`.
- The JJKM TMS page is hidden for now: `_build/tms.py` is kept but not built or linked, and `/transport-management-system/` redirects to the control tower service. To bring it back, restore `page_tms()` and its links from commit 7614f0c.
- Styles are in `assets/css/site.css`; behaviour (menus, slideshow, animations, form) is in `assets/js/site.js`.

After editing, rebuild every page:

```
python _build/build.py
```

## Publish

Upload everything in this folder **except** `_build/`, `_source/`, `README.md` and `preview.bat`. The pages keep the original site's URLs, and `sitemap.xml`, `robots.txt` and `404.html` are included.

The site is also published with GitHub Pages from the `main` branch: https://kmlal007.github.io/jjkmventures-website/ . Every push to `main` updates it within a minute or two.

## Before launch

- **Domain:** to serve the site at www.jjkmventures.com, set `SITE_PATH = "/"` in `_build/build.py` and rebuild (the 404 page uses it), add the custom domain under the repository's Settings → Pages, and point the domain's DNS at GitHub Pages as GitHub's instructions describe. That replaces the current live site.

- **Contact form:** it currently opens the visitor's email app with the enquiry filled in. To receive submissions directly, create a form endpoint (for example Formspree) and add `data-endpoint="https://..."` to the `<form>` tag in `page_contact()` in `_build/build.py`.
- **Photos:** stock photos from Wikimedia Commons, used under the licences on the Photo credits page. Keep that page while these photos are used. Replace them with your own photos in `assets/img/photo/` (same file names) whenever possible.
- **Figures:** market figures marked `TODO(client)` in `content.py` date from 2023–2025 and should be refreshed.
- `_source/` holds the text of the previous website and the old images for reference.
