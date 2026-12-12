# Publication pipeline

Run `nix build` to render and validate the self-contained site; open `result/index.html` or serve it locally. For iteration: `nix develop`, then `python tooling/build.py --out /tmp/noetica-site` (new/empty output), then `python tooling/check.py --root . --site /tmp/noetica-site`.

GitHub Actions builds from the catalog and uploads only the generated public site. The deploy job requires Settings → Pages → Build and deployment → Source: GitHub Actions. Existing branch-based Pages settings are not changed automatically; the root landing page is retained until deployment is verified. No private data or live dependency on legacy repos is used.

The initial renderer handles text-only imported packages; media, math typesetting, native concepts, claim ledgers, richer search and other work types are follow-on tasks. Markdown raw HTML is disabled intentionally; local links are validated and unsafe Markdown URIs rejected. Immutable legacy bodies remain intact; a subsequent revision may set body to a separate editable file (do not alter legacy/). Update work.json and catalog.json consistently. Catalogued withdrawn articles are omitted. The current source validator permits only the explicitly approved public legacy source, not private imports or native works; extend intentionally before adding those types.

Nix input uses the 25.11 release tag. Commit a generated flake.lock when Nix is available; lock generation has not been verified in the connector environment.

## Editable legacy revisions

Original `legacy/main.md` and `legacy/article.yaml` must always be present and match pinned Git blob hashes. Existing manifests default to inherited history `present`; if a pinned package has no changelog, set `source.history` to `absent-at-pinned-source` and do not fabricate `legacy/CHANGELOG.md`. Such packages require `current/main.md` and `current/CHANGELOG.md`, with `body` and `revision_history` pointing to those paths. The current changelog records only real Noetica edits and their limitations. The renderer labels the current text and independently displays inherited history or its explicit absence. Root-level cover images can be declared source-only exclusions with the same provenance metadata as converted illustrations. Never promote claims merely by editing formatting. General asset publication and native sources remain separate tasks.

Run regression tests with `nix develop -c python tooling/test_revisions.py`; the Nix build runs them before rendering.
