# TeamRopingSaddles.com

Static site. Edit `tools/`, then rebuild; do not hand-edit generated pages.

    python3 tools/build.py    # writes site/
    python3 tools/check.py    # links, layout and search checks (needs Playwright; mkdir -p /tmp/v)

- `site/` is the folder to serve.
- Maker records: `tools/makers.py`. Descriptions and sources: `tools/descriptions.py`.

## Status (2026-12-28)
- Not live. Private preview only.
- Directory: 38 makers, 22 with a published price.
- Next: update the images in `site/img/`. Al Dunning (aldunning.com) was requested as the image source; no images taken yet (the site returned 403).
