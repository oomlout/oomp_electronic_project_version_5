# Wave R · 53 source investigations

[Original diagnostics](../repair/diagnostic.md) · [Recovery receipts](../repair/recovery.json) · [Visual review](R-visual.md) · [Current ledger](../progress.csv)

The frozen forecast flagged 49 missing netlists, two missing outlines and two missing both. Eight projects are justified non-electrical designs. Seven Swirly Grids are cutout and lettering patterns. The floppy jewellery board has three unplated holes. None has evidence of electrical contacts or routing. All other 45 remain partial, including PCB-only projects, two isolated library fragments and two MCUME designs without boundaries. No complete electrical claims or accepted design reuse are counted in R.

The independent intake took 28.6 seconds of processing across 53 projects, checked 134 original files, 377 layer images and 1,058 presentation files. Visual review of all 53 examples took about three minutes. Two follow-up investigations took 237 and 290 seconds. Current board generation stages total 39.32 seconds and 20,798,123 bytes of board outputs, excluding the library, repair receipts and earlier failed attempts. The 657 preliminary groups include 2,845 recorded terminal identities. These counts include PCB observations with incomplete schematic scope. Eight recovered XML exports still lack usable unit placement information. They provide evidence for further review.

## Three improvements tested

1. **Recover legacy exports with provenance.** Seven exports passed group comparison, including TinyFPGA with verified TP aliases. The eighth, [6d3a76](../../wave_r/6d3a76/notes.yaml), had four repeated graphic references. Only eight characters in a derived historical copy changed. The four symbols have zero pins. All 72 terminals in 20 groups agree. Retain the original rejection and derived receipt. Use full-sheet images when there is no symbol location.
2. **Separate labels from electrical function.** A library named TinyFPGA caused USB and regulator misclassification. Strip library prefixes, check pad groups, and leave PCB-only patterns unclassified. The APDS header, SSD1306 display, MIC5504 regulator and isolated TLV62569 converter were rechecked. An empty BOM cannot establish mechanical status. The Big Red Box has 1,488 one-via signals, and several MCUME PCBs have substantial unassigned routing.
3. **Replace per-path PDF operations.** The first grid took 52.88 seconds. A batched vector stream and bounded text measurement drew it in 0.45 seconds. The 31-block board took 0.48 seconds in the drawing benchmark. Preview and link tests passed, including the previously omitted unplated holes. Original pilots retained their independent generator and regression checks.

## Remaining evidence and next pass

[80114c](../../wave_r/80114c/notes.yaml) has 56 of 58 matching groups. S1 wiring conflicts with the cached switch graphic. A trace crosses a netless jack pad. Do not assign a replacement pad or infer isolation. The exporter rejected J4 and a later retry timed out. The separate input review supports keeping the discrepancy open. For MCUME, never copy an outline from a different ID despite equal decoded features.

The B improvements helped distinguish reused modules from physical placement and isolated failures. Keep R available for further selective retries. Review C01 first, using the B forecast of roughly eight hours for 222 individually inspected projects as an upper planning reference only. Assign one worker to ambiguous examples, two circuit or visual reviewers and one lead. Check paired pull-ups behind jumper contacts, independent SDA and SCL supply evidence and renamed Eagle references before promoting any proposals. Carry partial cases to M.

## Revisit after J · eight recovered legacy designs

[Electrical review](R-placed-electrical.md) · [Visual review](R-placed-visual.md) · [Original receipts and new placements](../repair/placed) · [Updated coverage](../coverage/R.json)

The earlier finding of eight usable XML exports was the starting point. The original single-sheet files and exact cache fingerprints allowed a separate reconstruction. Eight boards are now complete. Eight non-electrical and 37 partial remain. Compared with their provisional versions the recovered projects retain 410 terminals across 76 reviewed blocks instead of 116 provisional groups. There are 62 new designs and 14 reuses. The latest stages for these eight took 23.18 seconds instead of 10.2, with 2.74 MB versus 2.58 MB. This excludes research, both independent reviews, navigation and the concurrent J work.

The two focused workers covered fd6705 and bd9b26. Reconstruction matched 124 net groups, 475 drawn wires and 116 non-power placements. TinyFPGA’s JTAG uses five signals on four footprint sites. Two isolated copper names match two XML no-connects. A nine-pad USB candidate lacks the board's six surface-mount shield lands. Keep the BOM claims and all site records separate. On dd607c the sheet captions put C4 by U6/U7 and C6 by U4/U9. The board positions put C4 by U4/U9 and C6 by U6/U7. Neither bypass is assigned exclusively by intent. On fd6705 and b7060d the header input and output share designs between boards but have distinct IDs from one another. Clock and data links retain distinct net evidence.

The new checks require exact original stamps, all cache pin declarations, one unit, explicit wire junctions and named labels. A midpoint label must meet one segment or a proven endpoint. No blanket legacy promotion. Two new regressions cover crossings and all four connector sites. All eight source audits and 76 browser hovers passed. Keep this recovery scoped to these exact sheets. The remaining repair cases still lack equivalent evidence. Continue with K as forecast in [the J review](J.md).
