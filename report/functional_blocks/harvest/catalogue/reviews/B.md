# Wave B · 20 of 20 electrical partitions accepted

[Dashboard](../dashboard.md) · [Electrical review](B-electrical.md) · [Visual review](B-visual.md) · [Repeat build](B-restart.json) · [Parts backlog](../missing_components.csv)

| Group | Focus | Blocks | Terminals | Contact sheet |
|---|---|---:|---:|---|
| B01 | Environmental and thermal | 27 | 244 | [Five boards](../contacts/B01.png) |
| B02 | Motion, optical and analog | 22 | 229 | [Five boards](../contacts/B02.png) |
| B03 | Native KiCad and SPI | 30 | 284 | [Five boards](../contacts/B03.png) |
| B04 | Controller, converter, serial, motor and TFT | 32 | 340 | [Five boards](../contacts/B04.png) |

All 1,097 schematic terminals have unique leaf ownership. The electrical reviewer checked 259 shared groups, 109 diagram links, 83 new designs and 28 reuses. BOM coverage was 207 matched, 15 candidates and 36 unknown. The 111 occurrences include layout variants within a design. The original ten projects passed their separate check with 65 blocks, 227 module records and 63 interactive pages. No physical or human approval is implied.

## Forecast and effort

Twenty individual packets used 4,549.9 worker seconds, averaging 227.5 seconds against Wave A's 250 seconds, down 9%. Independent electrical review took 407.8 seconds. The last visual pass spent 74.4 seconds across 20 boards and checked 26 pages, 802 hierarchy links, 111 comparisons and all four contact sheets. The last build spent 14.55 seconds in board stages, excluding checkpoint and review time. The board artifact ledger accounts for 5,893,899 bytes. The first B plus R rehearsal fit 949,821,319 bytes under the 950 MB Pages ceiling after compressing 127 existing explorers. Hosting still needs a size check for each future proposal.

Elapsed wall time from the initial 20:23 UTC preflight to the 21:08 UTC restart proof was about 44 minutes with three worker slots, pipeline development and R in parallel. At 27 accepted boards per hour, another 1,800 primary assignments would take about 66 hours at this manual calibration rate. No prior estimate for reuse or error rates was supplied.

## Three changes retained

1. **Separate evidence from design identity.** The two MQ135 bus projects have identical source bytes and use eight shared circuits. The sensor and LED also recur on the direct output module. Their 1.00 mm pads contradict a claimed 1.25 mm connector. Keep six matches per bus board as candidates. Native KiCad aliases on 3530cc were checked by UUID and complete terminal groups. The two thermal designs use different bus paths. Check both endpoints before merging.
2. **Draw the actual assignment.** A shared package can contain two leaf roles. Separate them by unit and pin. The visual pass caught a second rotation sign change on the Pro Mini and a clipped ATmega schematic. Corrected all 32 pads and increased the symbol window. A single header can stand alone. The shared viewer loads other boards on demand and the local page includes its own evidence.
3. **Resume by verified stage.** Interrupting abac98 after analysis produced one recovery and reuse of the same hash. Its owner confirmed BME280 despite BMP280 markings. The final rerun checked the 20 assignments in 16.23 seconds and detected zero changes across 808 artifacts and indexes. Shared reference tests now assert original membership even as the total number of examples grows.

The Wave A set comparison caught real mismatches in R and is retained. The original fixed six-slot layout and paired-example requirement were unsuitable for this range. No rejected experiment replaced an existing source or public ID.

## Next assignment

Proceed with C01, 20 boards beginning with e59407, 4afe56 and 8d7372. Use the lead for deterministic extraction and integration, one isolated packet worker for new bindings, and independent circuit and visual reviewers. Compare direct versus translated SDA and SCL, address jumpers, interrupt pins, bypass ownership and separate rail domains. Check every terminal, all hover targets and searches. Visually review at least two examples plus anomalies in each batch. Revisit R connector and sensor cases after role changes. Forecast C at about eight hours at the measured manual rate, then revise after the first batch with automation. The repair queue stays separate.
