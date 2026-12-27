# Wave R independent visual review

26 December 2026, 20:57–21:00 UTC, about three minutes. This agent review covers the first build, before corrections. The lead owns the rerender and retest. No hardware or human sign-off.

I inspected all 53 first pages on the 11 contact sheets and rendered the actual PDFs with Poppler at 930 pixels. The 94 renders covered 53 opening pages, 26 additional final pages and 15 board references. PyMuPDF found no extracted words outside the page on any of 143 block pages. Long lists use ellipses. Read the full records for connectivity.

| Contact | IDs in page order | Observation and correction requested |
| --- | --- | --- |
| [R01](../contacts/R01.png) | ca8884, 308c4f, 5f79b7, c7b7fc, 2c24b4 | Three distinct grid cutouts agree with the reference views. Check U2 SSD1306 on the Pico Dev, labelled Status. |
| [R02](../contacts/R02.png) | b8d908, 1fdb9b, fb34e8, c38baa, 8cc394 | Four further grids and a floppy ornament. The ornament reference shows three mechanical drills. Its block diagram shows only the perimeter. Label that limit or draw the holes. All eight artwork cases support zero electrical blocks. |
| [R03](../contacts/R03.png) | b5f219, 4512f5, 830891, fd6705, b7060d | Distinct left and right arcs. NAND Cat's I²C label needs more than net names. |
| [R04](../contacts/R04.png) | 95e860, 365ef9, 7ca623, ce97f9, b77063 | Both APDS previews label JP1 M06SIP Optical. Separate the header from U1 and flag the unresolved Shield Card placements. |
| [R05](../contacts/R05.png) | 033b43, b7ed25, 14e497, 3d80c3, e74f67 | The Big Red Box reference shows 1,488 isolated plated holes. Describe the field on the sparse block page. MCUME has unnamed copper. |
| [R06](../contacts/R06.png) | cf7833, 25918a, f75619, 697b7d, 579af2 | MCUME4 has extended edge strokes. Avoid treating their extents as a confirmed perimeter. |
| [R07](../contacts/R07.png) | 88761c, 0e8ea7, d4caf4, 2b4819, e556e4 | The first two show an unassigned REF** socket. Avoid implying a working memory circuit. Check U2 as for 308c4f. |
| [R08](../contacts/R08.png) | 164d24, f3ceae, 0cdb2d, 845569, dd607c | Same socket issue on 164d24. Calculator pad maps agree visually. They cannot show the routing difference. |
| [R09](../contacts/R09.png) | eb0c83, 6d3a76, bd9b26, b3d9ec, 0d6455 | Tiny FPGA A Programmer assigns Programmable logic to J1 USB and U2 MIC5504. Check connector and regulator roles. |
| [R10](../contacts/R10.png) | 03505a, 26a310, db9253, 80114c, b3c4cc | Flag 80114c's pin conflict. MCUME1 correctly omits the perimeter and pad geometry. State both missing inputs. |
| [R11](../contacts/R11.png) | b6ddc3, eee778, 12377b | MCUME3 also lacks both inputs. The two library sheets preserve local pad positions without invented edges. Review Minimal P4 U1 TLV62569DBV labelled Switch. |

Make partial status explicit on the 45 electrical or uncertain cases. Distinguish PCB nets from schematic evidence and preserve multiple reasons. The four missing-outline board reference PDFs show illustrative rectangular substrates with unknown dimensions. Use the block previews and [source diagnostic](../repair/diagnostic.md) for boundary evidence.
