# Wave M · closing review

[Full inventory](../reconciliation/boards.csv) · [Open decisions](../reconciliation/decisions.md) · [Dashboard](../dashboard.md) · [Machine totals](../reconciliation/summary.json) · [Restart evidence](M-restart.json)

The frozen 26 December catalogue has 1,883 unique full IDs. The ten retained pilot projects and the 1,873 assignments reconcile exactly to the live index and on-disk project folders. The [inventory check](../inventory.json) shows no additions or missing IDs. The original queue and survey hashes match. No new projects were admitted.

| Outcome | Projects | Blocks | Terminal records | Meaning |
|---|---:|---:|---:|---|
| Complete | 1,639 | 29,831 | 182,155 | Reviewed CAD partitions, including ten pilots |
| Non-electrical | 14 | 0 | 0 | Mechanical plates, fixture, ruler, cutout grids and artwork. Evidence in the inventory reason column |
| Partial | 230 | 6,741 | 35,915 | Provisional evidence, including PCB-only contacts |
| Blocked | 0 | 0 | 0 | No outstanding build failure |

Results match L’s forecast. The complete projects contain 20,995 distinct design IDs. 3,477 recur and 8,836 occurrences reuse an existing design (29.6%). Layout examples stay with the design. [65 historical reservations](../reconciliation/historical_origins.csv) have a name derived from an earlier example that is no longer a current member. Look up the active examples before reuse. No hardware was tested, no fitted population is implied, and no design was selected as an ideal.

## Verification and cost

The [event log](../events.jsonl) spans 6 h 38 min from first lease to final wave acceptance. The latest 1,873 board stages total 86.0 minutes and 942.3 MB, excluding shared files. All checkpoint attempts total 122.8 minutes excluding index construction and review. Eleven failed board checkpoints were recovered. Two interrupted leases were reclaimed. The final ledger has 22,146 events, 180 batch contact sheets and no open assignments. Queue processing used automated per-board evidence checks and grouped independent reviews. The agents inspected samples and exceptions. The large waves used grouped reviewer assignments instead of individual manual reviews for every board.

Reconciliation took 24.6 minutes. It rechecked current originals, input hashes, endpoint and independent receipts, all indexed memberships, MCP status, documentation and asset presence. All 36,507 assigned block hovers passed on the saved browser checks, in addition to the pilot regressions. The pilot build checked ten boards, 65 blocks, 227 parts and 63 interactive pages. The [local site rehearsal](../site_check.json) served nine examples and a compressed explorer on loopback. It packaged 8,500 files, including 1,873 hosted loaders and 257 compressed explorer copies, using 949,873,412 of 950,000,000 bytes. Compression is applied to the hosted copy as needed. Offline originals remain available. Rehearse any future changes before publication. No deployment, commit or push was run.

The full resume reopened all 1,873 assignments without rebuilding a board. All 25,763 file hashes and timestamps were unchanged. It took 829 seconds, including both snapshots. The M checks ran for about 40.4 minutes from L acceptance through the second snapshot, over the 12–35 minute estimate. Disk reads and repeated verification dominated. Retain separate reconciliation and resume checks for future runs.

## What changed at reconciliation

1. **Make decisions traceable.** The inventory now includes evidence for all 14 non-electrical records. Every partial board has one entry in the decision list, with all 462 links checked. The [repair recheck](../reconciliation/repairs.json) revisited the 53 R assignments. Eight were recovered from matching schematic libraries, wire positions and copper. Eight are non-electrical. Of the other 37, 31 lack a source schematic, three lack the original symbol libraries, one has incompatible switch and jack evidence and two are isolated sheets. The direct shield and page recovery from L do not resolve missing parent circuits or library evidence.
2. **Compare designs by function and by contacts separately.** There are [315 shared functions and 708 manufacturer examples](../reconciliation/vendor_comparisons.csv). Every diagram and analysis target was checked. Adafruit d42e21/B3 and SparkFun a1aca7/B2 both use a BME680. The first sensor block contains one capacitor and the second contains two. They have different circuit and placement signatures. In the [55 strict comparisons](../reconciliation/design_comparisons.csv), all five multi-owner groups pair SparkFun and SparkFun X. Count these as one manufacturer. No strict multi-manufacturer equivalence was proved. Do not infer physical interchangeability from a shared name or missing signature.
3. **Verify closed records with bounded parallel reads.** A 167-board trial spanning every wave verified 1,842 file hashes and timestamps in 42.1 seconds including repeated snapshots. Four readers check the independent files. PDF rechecks stay serial. The full regression run passed 91 tests in 319.74 seconds, with a further focused manufacturer grouping test passing. No failed experiment was retained.

## Remaining evidence

Use the [single decision register](../reconciliation/decisions.md) for 167 part, assembly or intent questions, 37 source or parent-project requests, 17 binary Eagle exports and nine schematic, copper or outline discrepancies. The BME280 identity decision applies to abac98. It does not clear 11c933's BME680 schematic conflict.

Across all reviewed and provisional records, 30,247 component occurrences matched, 2,106 have candidates and 12,194 remain unknown. [4,633 ranked groups](../reconciliation/missing_components.csv) retain source values, footprints and candidate IDs. Start with the 10 µF EIA3216 candidate on 75 boards, MCP73831 on 74 and MCP73831T-2ACI/OT on 66. Verify the suffix and charging option before combining records. Keep the read-only library unchanged.

[Headers by function](../../../../../navigation/functional_block/connector/header/BY_FUNCTION.md) covers 5,241 headers on 1,638 boards. All 41,824 pin assignments, 56 function groups, evidence links and sampled MCP type queries passed [verification](../headers/verified_all.json). The paired and nested checks from L recovered previously missed physical rows. A type explains the signals on a connector. It does not guarantee that an optional interface is assembled or active.

The frozen catalogue ends here. No next batch is scheduled. For a later evidence correction, follow the [targeted restart procedure](../README.md#restart-and-correction-checks), retain prior IDs and rerun the affected independent reviews.