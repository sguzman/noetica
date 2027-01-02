# Concept catalog

The registry preserves concept identities independently of article development. Each record has a stable ID, term and local materialization state. Source classifications and typed relationships are retained where available. The imported records contain no source entry prose or capture notes.

## Relationships and review

A relation points to another registered concept. Read it as a directional statement. The inherited relationships are source claims and remain open to review. Incoming links are generated from the same records.

The review file records provisional judgments about overlap, distinctions, specialization, expressions and possible corollaries. Preserve both IDs when two terms appear equivalent. A review can later establish an alias while retaining the earlier identity and its links.

The site generates suggestions from similar wording and selected source relationships. A suggestion requires examination of the concepts before any merge or new claim. A corollary needs an explanation of which assumptions make it follow.

## Development

Add or revise a record in `registry.json` when its identity or relationships change. Record reviewed judgments in `reviews.json` with a rationale. The public catalog, domain view, relationship graph and review page are generated from these sources.

Concepts can remain registered indefinitely. A separate research proposal is appropriate only when a distinct investigation is useful. Keep developed prose, provenance and revisions in a dedicated entry if a concept is later materialized.

## Local definitions and classifications

A registered concept can have a provisional gloss, scope note and example without becoming a full entry. These fields are local syntheses of the available descriptions. Revise them when a better interpretation emerges.

The catalog preserves original domain labels in `source_domains` when normalizing their spelling. `domain_basis` distinguishes normalized source labels from provisional local placement. Local relationships carry a reason and appear alongside inherited relationships in the graph with their origin marked.

## Specialization audit

Run `python3 tooling/audit_relationships.py` to print the current strict specialization cycles. Use `--check` to compare the result with `concepts/relationship-audit.json`. After changing specialization claims, regenerate the report and review changes before committing.

The audit normalizes `specializes` and `generalizes` into narrower-to-broader directions. It reports source and local claims separately. A cycle is a review signal and does not establish equivalence. Existing source claims remain intact. Run `python3 tooling/test_relationship_audit.py` for the regression tests.

## Conditional corollaries

`corollaries.json` records local arguments linked to existing concepts. Each record states its assumptions, conclusion and derivation. The conclusion is conditional on the assumptions and does not establish that they hold in a particular case. The catalog displays these arguments on a dedicated page and links them from the associated concepts. They are included in the graph export.

Run `python3 tooling/test_concept_corollaries.py` for schema and rendering tests. The Nix build also validates the records and checks the exported graph.

## Development coverage

The catalog's coverage page separates records with provisional definitions, records with public context but no definition, and label-only records. The classification uses existing public metadata and source links. Label-only records are not assigned meanings from their names alone. Further development requires adequate authorized context.

The graph export includes the same partition. Run `python3 tooling/test_catalog_coverage.py` for regression tests.

The [epistemic relationship review](EPISTEMIC-RELATIONSHIP-REVIEW.md) records a bounded examination of inherited links and the limits of a shared-source argument.

The [causal and evidential relationship review](CAUSAL-EVIDENCE-RELATIONSHIP-REVIEW.md) records additional provisional pair judgments.

The [prestige and abundance review](PRESTIGE-RELATIONSHIP-REVIEW.md) records the conditions and limits of the proposed links.

The [institutional relationships review](INSTITUTIONAL-RELATIONSHIP-REVIEW.md) records fifteen additional provisional pair judgments.

The [cultural interpretation and self-regulation review](CULTURE-AND-REFLECTION-REVIEW.md) records thirteen further provisional pair judgments.

The [adversarial verification review](ADVERSARIAL-VERIFICATION-REVIEW.md) records five further provisional pair judgments.

The [calibration and records review](CALIBRATION-AND-RECORDS-REVIEW.md) records twelve further provisional pair judgments.

The [review of inquiry records and stopping rules](INQUIRY-RECORDS-REVIEW.md) records ten further provisional pair judgments.

The [monetary functions and ownership review](MONETARY-FUNCTIONS-REVIEW.md) records ten further provisional pair judgments.

The [narrative interpretation review](NARRATIVE-INTERPRETATION-REVIEW.md) records nine provisional pair judgments.

The [review of power and procedure](PROCEDURAL-POWER-REVIEW.md) records ten provisional comparisons of review, dependence and revocation.

The [justification and review comparison](JUSTIFICATION-AND-REVIEW.md) records nine provisional judgments about evidential states, justification and review.

The [corporate reasons and allocation review](CORPORATE-MORAL-ALLOCATION-REVIEW.md) records nine provisional comparisons.

The [fiscal review and power comparison](FISCAL-REVIEW-AND-POWER.md) records eight provisional judgments.

The [jurisdiction and authority review](JURISDICTION-AND-AUTHORITY-REVIEW.md) records eight provisional comparisons of claims, competence and decision authority.

The [modeling and representation review](MODELING-AND-REPRESENTATION-REVIEW.md) records eight provisional comparisons of generation, predicates and visual meaning.
