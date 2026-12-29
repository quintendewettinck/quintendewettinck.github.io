# Website

My personal website.

**Live site:** [quintendewettinck.github.io](https://quintendewettinck.github.io)

<!-- ## Tech Stack

- Vanilla HTML, CSS, JavaScript
- Markdown content
- GitHub Pages hosting -->

## Development

Website content is edited in `content/*.md`. Every push to `main` builds and publishes the website through GitHub Actions (`.github/workflows/deploy.yml`).

```bash
# Preview locally: insert the content into the page (output in _site/), then serve it
python3 build.py
python3 -m http.server 8000 -d _site/
```

<!-- ## Structure

- `build.py` - Inserts the content into the main page
- `docs/index.html` - Main page
- `content/*.md` - Content (about, publications, resume)
- `docs/styles.css` - Styling
- `docs/script.js` - Functionality -->

Built from a template by [J Rosser](https://jrosseruk.github.io)