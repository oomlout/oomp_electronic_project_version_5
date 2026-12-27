# Wave F · 67 electrical and 13 partial

[First 45](F-early.md) · [Last 35](F-late.md) · [Visual review](F-visual.md) · [Coverage](../coverage/F.json) · [Missing components](../missing_components.csv)

The 80 Eagle boards ran for 34.6 minutes against the 14–20 minute forecast. The review workers hit a usage interruption. About 19 minutes elapsed before work resumed from 60 saved proposals. Both independent reviewers finished the original assignments, including 20 outstanding boards. The visual reviewer inspected 121 pages from 51 boards, covering all 13 partial cases and all 12 overlays. All final electrical receipts, raw checks and browser checks passed for their recorded scope.

There are 5,219 terminals in 821 blocks. Among 654 accepted occurrences, 508 designs were new and 146 reused. Reuse rose from 20% in E to 22%. Of 1,405 purchasing records, 869 have confirmed matches, 126 candidates and 410 unknowns. Latest board stages total 152.88 seconds and 27,976,617 bytes excluding shared navigation, compared with 286.58 seconds and 58,966,802 bytes in E. No hardware, ratings or assembly validation.

## Improvements retained

1. **Follow each control net.** Both READMEs show the supply and control groups with whole-net measurements. On 006fa0 the feedback pin sees 3.3 V directly after L1. Signed and fused rails, numbered inputs and polarity-only cells were initially undercounted. Rebuilt 17 affected boards after independent review. Confirmed 503 rows per README set including the negative rail on 8a645f and both polarity nets on 301799. Contactless groups stay separate, including 23 prototype strips on 95be97. Tests also cover 80114c, 6d3a76 and the 52f4eb mounting plate, without assigning schematic terminals to artwork.
2. **Check physical package and contact structure.** The E checks helped distinguish sensor pin names from connector signals. The SDA/SCL inversion on 06100a is in both originals. Keep the device mapping open. Implicit VCC and VBUS singleton pins on 2ba6f5 and 2ed476 have explicit power directions and corresponding copper. Compare terminals to physical connectors even where a pitch matches. Mini versus Micro USB, castellated pads and terminal blocks required downgrades.
3. **Keep status searchable.** The MCP search exposes independent catalogue status and returns a per-board decision even when no blocks can be justified. This separates a true mechanical board from a partial plate. Added machine-readable coverage by batch, complexity and source. Resumed review from the previous verified checkpoints and retained the full history.

## Next assignment

G01 starts with 5abc24, c39d42 and 94dc81. Plan 35–50 minutes for 212 assignments, 4,863 purchasing rows, 167 Eagle and 45 KiCad sources. Use two independent reviewers, one visual reviewer and the lead. Save proposals by batch to contain interruptions. Test interface roles at header level, controller identity, clocks, reset, boot straps and programming. Keep physical pinout and electrical function distinct. Check native aliases and exposed pads. Visually sample at least two from each batch plus all anomalies and verify the original ten.