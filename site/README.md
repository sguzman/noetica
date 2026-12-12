# Publication pipeline

Run `nix build` to render and validate the self-contained site; open `result/index.html` or serve it locally. For iteration: `nix develop`, then `python tooling/build.py --out /tmp/noetica-site` (new/empty output), then `python tooling/check.py --root . --site /tmp/noetica-site`.

GitHub Actions builds from the catalog and uploads only the generated public site. The deploy job requires Settings → Pages → Build and deployment → Source: GitHub Actions. Existing branch-based Pages settings are not changed automatically; the root landing page is retained until deployment is verified. No private data or live dependency on legacy repos is used.

The initial renderer handles text-only imported packages; media, math typesetting, native concepts, claim ledgers, richer search and other work types are follow-on tasks. Markdown raw HTML is disabled intentionally; local links are validated and unsafe Markdown URIs rejected. Immutable legacy bodies remain intact; a subsequent revision may set body to a separate editable file (do not alter legacy/). Update work.json and catalog.json consistently. Catalogued withdrawn articles are omitted. The current source validator permits only the explicitly approved public legacy source, not private imports or native works; extend intentionally before adding those types.

Nix input uses the 25.11 release tag. Commit a generated flake.lock when Nix is available; lock generation has not been verified in the connector environment.
