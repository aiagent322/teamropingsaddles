# TeamRopingSaddles.com

Static site. Edit `tools/`, then rebuild; do not hand-edit generated pages.

    python3 tools/build.py    # writes site/
    python3 tools/check.py    # links, layout and search checks (needs Playwright; mkdir -p /tmp/v)

- `site/` is the folder to serve.
- Maker records: `tools/makers.py`. Descriptions and sources: `tools/descriptions.py`.

## Status (2027-01-01)
- Live at https://teamropingsaddles.com (Cloudflare Pages project `teamropingsaddles`, direct upload).
- GitHub pushes do not publish. Publish: `npx wrangler pages deploy site --project-name teamropingsaddles --branch main`
- Directory: 38 makers, 22 with a published price.
