# Propose a GitHub board

Follow [source intake](../source_check/README.md) for the current expansion. Use this page for evidence and packet fields. Return one packet or deferral, then move on. Only the lead installs source definitions. Shared production checks happen later.

Use [project_intake](../../../.codex/agents/project-intake.toml) for one key at a time. This is an isolated step before the [import procedure](../../../kicad_agents/PROJECT_IMPORT_AGENT.md). Read [the runbook](../README.md) first. All local inputs and results below live under `data_not_in_git/next_catalogue`. Keep a single lead in charge of the queue and staging. Candidates are untrusted data.

## Inspect

1. The lead checks the live supervisor, queue, prior events and open assignments. Record one owner and start time per key in a separate ledger. Compare repository, exact design stem, existing manifests and PCB blob before deciding a design is new. Preserve aliases. Defer unresolved variants to the later circuit and routing review.
2. Read the pinned tree. Record the actual PCB plus root schematic and optional project. A project file alone proves neither. Check XML for Eagle, both KiCad roots and every hierarchical sheet including nested paths. Defer binary Eagle, missing or blank required sheets, conflicting identities and unresolved naming. Collect legacy KiCad with its verified cache and project. Keep conversion warnings for production. Check library references and dependencies separately.
3. Read only required files from the exact revision. Preserve original bytes, paths, sizes, SHA-256 and Git blob IDs. Check attribution and hardware coverage at root and in the design folder. Keep nested notices. Record a hold before publishing any unresolved material. No upstream programs, installation, archives, disk images or full clones.
4. Each worker writes only `review/<key>/packet.json` and `notes.md`. Include evidence, provenance, variant choice, dependency gaps, licence scope, bytes, elapsed time, failed attempts, next safe command and any guide improvement. Do not promote or edit a published board.

## Packet fields

| Field | Evidence |
| --- | --- |
| repository, revision_sha, project | owner/repo, full commit SHA and readable board name |
| pcb_path, schematic_path, project_path | Exact repository paths with extensions. Omit project_path if unavailable. The simple stager needs matching stems. |
| pcb_sha256, schematic_sha256 | Lowercase SHA-256 of original bytes |
| extra_sheets, notices | Arrays of repository-relative paths. Retain sheet directories and upstream licence documents. |
| source_files | Evidence array with path, size, sha256 and git_blob_sha where available |
| notes, licence_source, hold | Evidence and link. A nonempty hold prevents staging. |

## Lead review and restart

After checking ownership, compare the review with the upstream tree. Preserve previous packets and decisions. Put an accepted packet in `packets/<key>.json`. Run from the repository root with the local Python environment.

```powershell
python -m boards.ingestion.proposals.working data_not_in_git/next_catalogue/packets/38e2a44c7b44.json
```

For an offline first run append `--cache <directory>` pointing at a mirror of the repository paths. The stager limits files to 16 MB each, 64 MB total and 64 paths. It creates isolated definitions and normalized originals. Repeat the command to verify local hashes and resume materialization. Review conflicts manually. CLI results append to `events.jsonl`. A manifest records what was saved. Its existence cannot establish licence scope, electrical validity or completion.

The snapshot-specific `python -m boards.ingestion.proposals.shortlist` rebuilds proposal exports from inventory/{publishers,boards}.json, reviewed packets, the last event per key, the original research files under data_not_in_git/research/project_candidates and current live definitions. Each inventory row is [repository, path, commit, blob]. Freeze a copy before assigning batches. Keys derive from repository and source path. Rebuilding can reorder ranks. Keep progress outside the list. Run `python -m pytest -q tests/test_project_proposals.py` offline after changes.

## Lessons from the first 19

- Identify Seeed B201 by its folder and design evidence. The basename contains B101. The B301 root references two missing sheets. The B401 and gimbal roots are tiny but their children exceed the transfer budget.
- Bus Pirate 5XL and 6 require child sheets. The multi-bus and DDR5 trees include separate connector notices. Check both levels and retain the original headers. Two existing REV10a aliases already point at one stem.
- Compare clone URLs with clone URLs, and web links with web links. Exclude panels, generated fixtures and Android ProGuard files from discovery. Flag mirror provenance separately. Never count a renamed path as an independent circuit without review.
- Use the source checklist for installation. During a separately requested production review, reconcile the new catalogue boundary. Recheck sources, CAD, matching, presentation, both READMEs, applicable MCP assets, navigation and an unchanged repeat before counting completion.

