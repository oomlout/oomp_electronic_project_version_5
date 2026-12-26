# Legacy schematic scratch export

This helper exports a single flat, manifest-verified legacy Eeschema sheet and its same-name project and cache. It writes only to a **new scratch directory**, leaves original bytes untouched, and does not publish MCP assets or create a modern KiCad schematic.

```powershell
.\.venv\Scripts\python.exe -m boards.ingestion.legacy.export.working `
  config/part_details/<board-id>/original `
  data_not_in_git/ingestion_swarm/<new-scratch-directory> `
  --expected-commit <commit-from-source-receipt>
```

The command checks every manifest file hash and the recorded commit, stages copies, and verifies exported component references, cache pin maps, terminal identities and the one-page PDF. It prints and saves a receipt with input and output hashes. Missing or ambiguous files, multiple units, repeated references and hierarchical sheets are rejected. Supply `--cli <path>` to select KiCad and `--timeout <seconds>` to change the per-command timeout.

The XML netlist and PDF are evidence from the legacy source. The helper does **not** extract annotations or placements, compare PCB connectivity, verify electrical rules or establish device correctness. Its receipt marks annotations and placements unavailable. Review source wiring and PCB terminal membership independently before using or publishing the result.
