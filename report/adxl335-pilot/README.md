# SparkFun ADXL335 breakout pilot

![Blender studio render of the ADXL335 breakout with the central sensor footprint exposed](../../parts/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/images/pcb_studio.png)

**Hold the unattended collection run.** The stochastic queue resumed correctly. Production stopped on a line-ending mismatch, and the 3D assembly omitted the accelerometer.

## Run results

The test used the board's saved KiCad sources, seed 42 and a 30-minute work budget. The first pass forced all nine stages and regenerated the PNGs. The second used the same selection and seed with ordinary checkpointing.

| Stage | Fresh build (15m 17s) | Retry (3m 44s) |
| --- | --- | --- |
| Extract, match, docs, images, interactive BOM, assembly, Blender | Seven completed | Seven reused |
| Production | Refused to overwrite the saved OOMP design | Same failure |
| Web manifest | Blocked by production | Still blocked |

Both runs exited with code 1. The PCB, schematic and project file retained their original SHA-256 hashes. The board explorer and interactive BOM were generated, both board and schematic SVGs parsed, all five PNGs decoded, and the assembly GLB contained 19 meshes. The extractor found 12 PCB footprints, 17 schematic symbols and 24 matching named-net connections with zero disagreements. [Fresh run](cold.json) · [Retry](warm.json) · [Studio render](../../parts/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/images/pcb_studio.png)

## What needs attention

1. **Saved design checksums.** Five protected files in this workbook matched their recorded hashes after converting CRLF to LF. The production check compared raw bytes and stopped before JLC export. Across 572 *other* source-eligible workbooks, all 2,724 flagged files matched after line-ending normalization. A repair should recognize this exact equivalence and keep refusing substantive edits. [Line-ending audit](line-ending-audit.json)
2. **Physical component classification.** The matcher classified Eagle reference `U$4` as artwork despite its ADXL335 footprint, 17 pads and six named nets. Assembly placed C1–C4 and SL1, giving five modeled devices out of six. The saved coverage excludes the sensor entirely. A collection scan found 109 artwork exclusions on 75 boards with at least three distinct named nets on numbered pads. These are candidates for review. [Placement coverage](../../parts/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/data/blender/coverage.json) · [Flagged references](multi-net-exclusions.json)
3. **Assembly purchasing data.** Running the JLC exporter independently on an isolated copy of this same board produced a ZIP with 29 intact entries. The BOM and placement CSV include the accelerometer, which needs a verified LCSC number. They also include two fiducials and two silkscreen logos as components. Matching, assembly and purchasing need consistent rules for recognizing physical parts. [Diagnostic BOM](diagnostic-bom_jlc.csv) · [Placement CSV](diagnostic-cpl_jlc.csv)
4. **Fabrication data.** The original Eagle stack-up specifies layers 1 and 16, and all routing is on those two layers. The saved KiCad import declares 16 copper layers, so JLC exported 14 extra inner layers. A separate DRC run directly against the workbook board found 8 errors, 60 warnings and 13 unconnected items. Use the workbook DRC for board review because the isolated export used a scratch library context. [Eagle stack-up](../../parts/oomp_project_github_sparkfun_adxl335_breakout_adxl335_breakout_current/data/source_eagle.brd#L2219) · [Workbook DRC](canonical-drc.json)

## Collection readiness

A read-only inventory found 915 workbooks. Of these, 892 pass the source gate and 23 have an upstream error marker, including 10 missing a saved PCB. The single-board timing should not be extrapolated across the collection. Production rebuilds the component candidate index by reading 903 saved extractions totaling 2.06 GiB on each conversion. Sharing that index across a batch would reduce repeat work. [Collection preflight](collection-preflight.json)

Only the ADXL335 workbook was executed. The upstream refresh and AI intake were outside this saved-source test.
