# Wave C visual review

I inspected all 12 contact sheets and every page of 46 selected boards (108 pages), including all 14 partials in these snapshots. **Five first-pass findings went to the lead for correction.** This review records the files as inspected. See the [timings and SHA-256 records](C-visual.json) for the exact versions. Later builds need separate verification.

## Findings

- The first PDFs replaced units with question marks on c5865a B10, b0e3c4 B13, f4b591 B11 and 381743 B15. Check that the corrected sheets retain 105 mΩ, 105 mΩ, 30 Ω and 2.2 µH respectively.
- The 17f708 sheet says LIS331 in the title and LIS3DHTR on B6. Its original proposal omitted a warning. Retain both identifiers and flag the discrepancy pending source review.
- The b68908 sensor label and the 674634, 8cf001, 8bb123 and 406e63 titles use ellipses. Their model names remain legible. The 4afe56 and 65bfe5 footers abbreviate long copper findings. Use the analysis for complete issue lists and net names.

## Coverage

The automated pass checked 490 pages against the saved board analyses, including 2362 cards, 12851 mapped pad centres across the boards and 14633 ordered link targets. No missing cards, pad position or colour differences, out-of-bounds words or links, stale PNGs or omitted queue tiles were found. The measurements cover the published projection. They do not verify raw CAD, electrical decisions, remote links, browser interactions or hardware.

The first sample render through this report took 445.6 seconds including waits for batch generation. Automated checks used 92.9 seconds and Poppler sample rendering used 121.6 seconds. These intervals can overlap.

| Batch | Inspected PDF IDs | Pages viewed | Observation |
|---|---|---:|---|
| [C01](../contacts/C01.png) | 4afe56 11c933 | 4 | Both partial headers and warnings repeat on page two. DS3231 has a top notch and a B7 continuation. BME680 and BME280 are both named in the warning. |
| [C02](../contacts/C02.png) | b300ea 8c38e5 | 5 | The MCP9600 sheet ends with ferrites B13 and B14. The MLX90393 sheet keeps JP2 and JP3 apart and the full title fits. |
| [C03](../contacts/C03.png) | 6bf0fa e8b92a | 2 | The two VEML boards show distinct five-pin header layouts. Only the 6075 matrix distinguishes the translated clock and data nets. |
| [C04](../contacts/C04.png) | 408fd1 abdced 6d421f b0346a | 8 | The two MLX90393 mounting holes and the VCNL4040 B7 continuation are clear. The full and Mini OPT4048 sheets retain UNK0X44 through UNK0X46, with R5 and R8 respectively. |
| [C05](../contacts/C05.png) | 31610c a4c0ba b68908 b8811a c5865a 4dc7a7 | 10 | Both SCD boards show four cards and four corner holes. The soil probe tip fits. T5403 flags T5400 at U1. The ZMOD4450 label is shortened. The Gator UV transistor value lost a unit. |
| [C06](../contacts/C06.png) | 9631b4 7a27aa 95a7a2 43f33f a2f44d b56a90 | 12 | STCC4 and SHT40 appear between separate cut-outs. VEML7700 ends with R1. Four partial sheets identify the DPS310, ADXL375, AS7343 and ENS161 discrepancies on both pages. |
| [C07](../contacts/C07.png) | ddf756 17f708 674634 | 7 | The two FXOS and FXAS pad arrays stay distinct over three pages. The LSM6DSOW title shortens after STEMMA. The LIS331 title conflicts with B6 without a warning. |
| [C08](../contacts/C08.png) | b9d961 30c6a1 fa909c dbf220 23ceca 98841a 188ece 8cf001 8bb123 406e63 | 21 | Both SCD boards identify X1 as a sensor and keep SJ1, SJ2 and SJ3 separate. SPA06 and four VL53 variants carry partial warnings. The three abbreviated titles preserve distinct model names. |
| [C09](../contacts/C09.png) | cc8a6e 92a57e b0e3c4 f4b591 | 12 | The side recesses on the 10 DOF outline and MicroMod connector and internal slot fit. The Gator Environment and LSM6 DSO pages lost resistance units. |
| [C10](../contacts/C10.png) | 65bfe5 489b92 381743 | 16 | The Spectacle sheet shows 26 blocks over five pages. All eight weather bit pages retain the J10 warning through the B43 continuation. Pulse oximeter B15 lost the micro prefix. |
| [C11](../contacts/C11.png) | c5614e 27af3f | 6 | Two three-page native KiCad examples distinguish 3.3 V and 5 V signal names. The portrait APDS board ends with two headers. The square CCS811 board retains B16 reset bias. |
| [C12](../contacts/C12.png) | 256672 697fc3 | 5 | The two-tile sheet includes both boards. BMA456 ends with the J6 strap. GM-502B separates JP3 and JP4 across pages and ends with C5 and C3. |
