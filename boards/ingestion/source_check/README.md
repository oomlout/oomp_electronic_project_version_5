# Source intake

[Copy the source intake goal](goal.txt)

Use this workflow when asked to ingest, collect, add or prepare boards for matching. A request to build, verify or repair boards has a different scope. For intake the deliverable is **one checked source definition in the main checkout per distinct board**, plus an ordered list of the new IDs for later production.

## Where to stop

| Owner | Work | Evidence |
|---|---|---|
| Intake | Identify the design, collect the pinned sources and check the installed definition | `ingested` in the intake ledger |
| Production | Convert, extract, match, prepare linked KiCad and generate outputs through the regular build | Build results and failure logs |
| Review | Investigate failures and ambiguous choices, verify outputs and reruns | Verified completion in the production ledger |

Ingestion ends before conversion. No matching, model checks, net comparisons, classification, artwork, docs generation, MCP refresh, shared indexes, rendering, publishing, or automatic sync. Leave the expensive checks intact for the later pass. The old `resume.ps1`, expansion `cycle`, `working`, `preflight.register`, `accept`, live retry scripts and build/watch launchers are **not intake commands**. Do not clear their stop flags.

## Start or resume

1. Work from the main checkout. Confirm no writer is modifying the inventory or target definitions. Keep a single lead writer. The optional [project_intake agent](../../../.codex/agents/project-intake.toml) investigates one difficult key in isolation. Use deterministic local checks for ordinary records.
2. Set the workspace to `data_not_in_git/next_catalogue`. Verify `plan.json` against `expansion/snapshot.json`. Keep the original queue and any separately frozen sibling inventory immutable. Walk ranked rows first, then alternatives, holds with new evidence, then distinct additional layouts in the pinned repositories. Use stable keys, never a row number alone. Do not restart the pilots or replay the previous production backlog.
3. Read `expansion/reports/pause_20261229.md` when present. Join the inventory, acquisition receipts, identity records, existing main and staged definitions and previous intake events. Treat `ADDED` as a definition and `local analysis` as a staging decision. Neither is proof of live installation. A production error is not a source failure.
4. Build a separate, current lookup once from main definitions and manifests. Compare full ID, short ID, repository and design path, PCB digest, aliases, mirrors and revision family. Update it after each installation. Never rewrite the frozen baseline. Skip already installed identical designs, including those still awaiting production checks. Preserve existing files and decisions. Defer conflicting IDs, pins or unclear revisions.

## One fast pass per design

- Reuse local pinned files before fetching anything. Prefer existing `expansion/acquired/<key>.json`, `expansion/identity/<key>.json`, packet and matching `config/part_details/<id>/` in staging. Inspect the authored YAML and source manifest. Match the key, exact repository, revision, design and upstream paths to the evidence. Use the [proposal packet format](../proposals/README.md#packet-fields) for new inputs. Keep a minimal record for every rejection.
- For missing inputs use the pinned tree and selective downloads. Preserve upstream bytes, Git blob IDs where available, SHA-256 and original paths. Include actual PCB and root schematic, project when present, hierarchy, required local dependencies, caches and notices. No full clones, archives, firmware, OS images, executing upstream code or traversing redirects on disk. Check the source format rather than trusting extensions. A project file alone is insufficient.
- Public GitHub hardware is eligible for local intake even when software notices or licence scope are unclear. Preserve the notices and attribution. Flag restrictions, conflicts and missing evidence separately without inventing a licence. Legacy conversion advisories can wait. A missing required sheet or dependency must be deferred.
- Check the proposed definition using the command below. Review identity and dependencies separately. Run a small mixed pilot and then work in batches of 25 with a single pass per ID. A bad input should cost one short investigation. Record the reason, evidence and next action and move on. Retry transient transfers only with a bounded backoff. Revisit technical issues when new evidence arrives or in the repair phase.
- The lead installs **only** the authored `working.yaml` and verified `original/` tree, including `source_manifest.yaml`, under `config/part_details/<id>/`. Preserve the taxonomy, project fields, provenance and `catalogue_expansion` key, batch and `linked_cad: true` for expansion boards. Preserve any genuinely authored auxiliary inputs separately for review. Exclude the generated CAD section, generated profiles, scratch data and `parts/` outputs. Do not overwrite existing targets. Use a checked temporary directory on the same volume, recheck ownership, then rename into an absent destination and verify the installed bytes. Reconcile an interrupted transfer before retrying.
- Record `ingested` only after the installed check, identity comparison and source evidence agree. Append the ID to the production handoff once. Never mark it `complete` or queue a render here. A definition-only addition can temporarily put shared indexes behind the live inventory. The old whole-board transfer expects an absent destination. The later build must use the installed definition in place.

## Quick local check

From the main root, replace the placeholder with one or more full IDs. Omit `--staged` to read the main checkout.

```powershell
.\.venv\Scripts\python.exe -B -m boards.ingestion.source_check.working --staged <id>
.\.venv\Scripts\python.exe -B -m boards.ingestion.source_check.working <id>
```

The [read-only checker](working.py) prints one JSON line per ID and exits nonzero if any need review. It checks taxonomy, repository, commit and design agreement, source lists and local hashes, Eagle XML or KiCad file structure, modern sheet references and expected legacy input files. It does not fetch data or establish upstream authenticity, circuit correctness, dependency completeness or uniqueness. A `check_passed` result is one input to the decision. The lead still compares the pinned packet and identity evidence.

## Handoff

Keep a separate `data_not_in_git/next_catalogue/intake/` with an append-only `events.jsonl`, current `ledger.json`, `ready_ids.txt`, `deferred.jsonl` and a short `README.md` covering totals, last checkpoint and exact restart command. Log UTC, key, rank, ID, revision, SHA-256 of the manifest and authored inputs, outcome, reason, bytes and duration. Never write the production ledger or count a staging copy twice.

Use disjoint outcomes of `ingested`, `already_present`, `duplicate`, `deferred` and `excluded`. Keep unfinished records pending. On resume check the prior receipt and live hashes, and recover interrupted records from verified evidence. Rebuild the ordered handoff from the ledger so a crash cannot lose or duplicate IDs. Report unique new IDs per elapsed hour, acquisition time, check time and deferrals separately. Once intake is exhausted, stop for the user. Production and quality review are separate jobs.
