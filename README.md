# Jaya Vishwakarma — Portfolio

A visually striking, fully responsive single-page developer portfolio built from
Jaya's resume. **No frameworks, no build step** — just HTML, CSS, and vanilla JS.

Aesthetic: **dark / neon glassmorphism** with an animated gradient background,
glass cards, scroll-reveal animations, a typewriter hero, animated stat counters,
scroll-spy navigation, a light/dark theme toggle, project filtering, and a
working contact form.

## Files
- `index.html` — page structure & content (each section is clearly commented)
- `styles.css` — theme tokens, glassmorphism, animations, full responsive layout
- `script.js` — preloader, theme toggle, scroll-spy, reveals, typewriter, counters, filtering, contact form
- `assets/resume.pdf` — downloadable resume (wired to the nav **Resume** button)
- `assets/og-image.png` — 1200×630 social-preview image (OG/Twitter)
- `make_resume.py` / `make_og_image.py` — regenerate the PDF / OG image

## Run locally
Open `index.html` directly, or serve it:
```bash
cd portfolio2
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy (free)
- **Netlify / Vercel / Cloudflare Pages** — drag-and-drop the `portfolio2` folder.
- **GitHub Pages** — push the folder contents to a repo, then
  Settings → Pages → Build from branch → `main` / root.

After deploying, update the absolute URLs in the `<head>` (canonical, `og:url`,
`og:image`) from `https://jaya-vishwakarma.dev/` to your real domain.

## Features & how to configure

### Contact form
Uses [Web3Forms](https://web3forms.com) (free, no backend):
1. Get a free access key at web3forms.com (just enter your email).
2. In `index.html`, replace `YOUR_WEB3FORMS_ACCESS_KEY` with your key.

Until a key is set, the form **gracefully falls back** to opening the visitor's
email app pre-filled to `jayas9239@gmail.com` — so it works either way.

### Theme
Auto-detects OS preference and is toggled via the nav button; the choice is
saved in `localStorage`.

### Resume PDF
The nav **Resume** button downloads `assets/resume.pdf`. Regenerate after edits:
```bash
python3 make_resume.py     # needs: pip install reportlab
```

### Social preview image
`assets/og-image.png` is wired into OG/Twitter meta tags. Regenerate with:
```bash
python3 make_og_image.py   # needs: pip install pillow
```

### Projects
Filter buttons (`All / Java / Backend / DevOps`) filter cards by their
`data-tags`. Add a new project by copying a `.project` card in the Projects
section and setting its `data-tags`.

## Accessibility & performance notes
- Respects `prefers-reduced-motion` (disables animations/typewriter).
- Semantic landmarks, ARIA labels, keyboard-focusable controls.
- Inline SVG favicon, system fonts fallback, lazy reveal via IntersectionObserver.
- Includes JSON-LD `Person` structured data for richer search results.
