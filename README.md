# minchucreations.com

Static site for Minchu Creations. Plain HTML and CSS, no build step, hosted on GitHub Pages.

| Path | Page |
|---|---|
| `index.html` | Studio home |
| `culler/index.html` | Photo Culler (beta sign-up) |
| `planner/index.html` | Planner (waitlist) |
| `404.html` | Not found |
| `assets/site.css`, `assets/site.js` | Shared design system and behaviour |
| `_partials.html` | Head, header and footer to copy into new pages |

Run locally (root-relative paths need a server):

```bash
python3 -m http.server 8080
```

Sign-up buttons are `mailto:hello@minchucreations.com` links until a Kit form exists.
`hello@` must forward to the brand Gmail before launch.
