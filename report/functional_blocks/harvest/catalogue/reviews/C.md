# Wave C · 180 accepted and 42 partial

[Early electrical review](C-early.md) · [Later electrical review](C-late.md) · [Corrections](C-corrections.md) · [Source aliases](C-alias.md) · [Visual review](C-visual.md) · [Open cases](../progress.csv)

The 222 assignments ran from 21:10:58 to 21:33:07 UTC, about 22 minutes against the eight-hour manual calibration forecast. This corresponds to about 488 accepted boards per hour, including reviews. Automated terminal checks and two independent circuit reviewers replaced most individual packets. The isolated Si7021 packet still took 254.7 seconds. The early review took 452 seconds, and the sampled visual review took about 446 seconds. Per-board stages total 346.35 seconds. The ledger records 76,037,863 bytes of board artifacts, excluding shared indexes. Time and storage will rise with complexity.

The final partitions include 12,835 terminals and 2,352 blocks. Among the 180 accepted boards, 1,211 designs were new and 554 occurrences reused designs. The 42 partial boards carry 587 additional provisional occurrences. Component evidence contains 2,619 confirmed matches, 47 candidates and 411 unknowns. Hardware and fitted variants remain untested.

## Three improvements retained

1. **Compare ordered external functions.** A matching local circuit is insufficient to merge unlike interfaces. Preserve aliases and use the entire pin group. Both OPT4048 boards now reconcile all 44 contacts. The DS3231 discrepancy on 4afe56 remains partial. Its original sheet and both PCBs ground pins 5 through 12, while the exported netlist isolates them. The raw-source checker also found the DTR pair on 489b92. Keep these differences open.
2. **Follow the bias branches.** Split the BMA456 auxiliary header from SCX and SDX and trace VDDIO via jumper pins. The exposed pad and solder paste distinction on e59407 makes a useful counterexample to blind circuit reuse. Separate mixed resistor units, retain the sensor purpose of the three switched illumination modules, and hold disputed sensor identities as candidates. [Sixteen source rechecks](C-corrections.json) passed, ten with corrected groupings and six with recorded exceptions.
3. **Check the rendered text as well as its bounds.** The visual reviewer inspected all 12 contact sheets and 108 pages from 46 projects. The initial pass covered 490 pages, 14,633 ordered link targets and five visual exceptions. The corrected PDFs show 105mOhm on c5865a and b0e3c4, 30Ohm on f4b591, 2.2 µH on 381743 and an explicit LIS331 versus LIS3DHTR warning on 17f708. All 222 final viewer checks and raw-source audits have receipts. Earlier native KiCad and variable drawing changes supported these boards. No ideal was selected.

## Next assignment

Start D01 with 64fa9f, 132808 and 83930e. Use one lead, two independent electrical reviewers and a visual reviewer. Verify direct connector maps and mirrored pitch, passive-only modules and apparent artwork before assigning non-electrical status. Use the same alias rules and check R header and no-net cases for regressions. At the observed board rate a first estimate for 225 D assignments is 23 minutes. Keep at least three visual samples per full D batch and inspect every anomaly. Repeat B and the affected C corrections when modifying shared logic.
