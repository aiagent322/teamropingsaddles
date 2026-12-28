# TeamRopingSaddles.com

Static site. Edit `tools/`, then rebuild; do not hand-edit generated pages.

    python3 tools/build.py    # writes site/
    python3 tools/check.py    # links, layout and search checks (needs Playwright; mkdir -p /tmp/v)

- `site/` is the folder to serve.
- Maker records: `tools/makers.py`. Descriptions and sources: `tools/descriptions.py`.
