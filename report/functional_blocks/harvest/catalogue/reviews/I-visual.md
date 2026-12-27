# Wave I visual review

I inspected all twelve contact sheets and opened 104 individual PDF pages from 94 boards, including every visual finding. All 420 diagram pages on the 178 boards passed the final static checks. The [review record](I-visual.json) includes the queue hash, file hashes, sampled pages, earlier checks, findings and timings.

## What changed

The first review found abbreviated headings, descriptions or warnings on 45 boards. I reopened the affected diagrams after the lead revised the layouts. The final pages retain the headings and descriptions in full, including the switch on the Noisy Cricket, the shared ground on the SHTC3 jig and the touch signals on the TFT headers. Longer footers now fit across two lines. The PDF still shortens 10 long component lists and 640 port lists. The local viewers retain the full references and shared nets.

The local viewer for 758303 reached 260 characters in this checkout. Both READMEs now open the shorter `blocks.html` copy, including JP1’s link to B1. Its bytes match the full file. The planned Pages URL is unchanged.

Three boards display partial evidence. The serial alphanumeric driver (936b9e) lacks independent verification of the original binary Eagle contacts. The SHTC3 test jig (fc42ea) and RTK display (3b031c) lack routed segments and vias. The warnings remain visible. The second RTK display (53c1be) has its own record and pad map.

## Visual samples

| Sheet | Boards | PDF pages | Boards opened | Observation |
|---|---:|---:|---:|---|
| [I01](../contacts/I01.png) | 15 | 17 | 4 | The MAX9814 warning about missing NC1 and NC2 is intact. The STEMMA amplifier keeps VO+ and VO- separate on the second page. |
| [I02](../contacts/I02.png) | 15 | 19 | 6 | The two alphanumeric cards identify LED1 and LED2. The 128×64 OLED preserves the literal backslash in its P0\0 header reference. |
| [I03](../contacts/I03.png) | 15 | 23 | 10 | The camera ring follows odd-numbered LEDs from LED1 through LED15. Neo Jewel variants differ at their pads and edges. The LCD selection warning and the binary Eagle limitation remain visible. |
| [I04](../contacts/I04.png) | 15 | 21 | 5 | The 16-pixel ring identifies JP1 and JP2 separately. The robot board carries the power overlay across three pages. The button board shows all JP1 and JP3 castellations. |
| [I05](../contacts/I05.png) | 15 | 29 | 5 | The jig marks J3 as isolated from the target bus. The Audio BFF and I²S amplifier retain both rows of castellated contacts. The headphone board separates TP1, TP2 and TP3 on page four. |
| [I06](../contacts/I06.png) | 15 | 43 | 6 | The PCM5122 DAC mode and stereo output cards align with separate headers. The stereo MAX98357 separates the two speaker filters. The SparkPunk chart carries B31 onto page six. |
| [I07](../contacts/I07.png) | 15 | 35 | 12 | The round TFT outline and the OLED cutouts remain distinct. The e-paper pages identify the independent display, SRAM and SD selects. |
| [I08](../contacts/I08.png) | 15 | 45 | 14 | The TFT pages pair card and panel selection with the touch interface. The e-paper variants preserve the separate enable and busy names. The 40-pin board keeps its LEDK return note. |
| [I09](../contacts/I09.png) | 15 | 41 | 10 | The Pi TFT host appears separately from the four button switches. The parallel breakout shows both headers. The LCD backpack distinguishes the control bus from the LCD contacts. |
| [I10](../contacts/I10.png) | 15 | 39 | 7 | The two Micro OLED test pads occupy the same position on opposite copper faces. The pixel maps show the 5×5 array, the 24-pixel Particle board and both ring sizes. |
| [I11](../contacts/I11.png) | 15 | 65 | 9 | The two 24-pixel rings differ at their inputs. The 60-pixel quarter has 15 pixels. The Big Easy Driver and TLC5940 diagrams preserve the last blocks on page seven. |
| [I12](../contacts/I12.png) | 13 | 43 | 6 | The BMP390 diagram retains the BMP388 schematic conflict. The RTK display identifies the shared I²C bus separately from the SD lines. The serial motor driver closes with its reset circuit. |

## Checks and limits

Every first-page preview matched a fresh PDF rendering and the contact tile in queue order. I checked 2,091 block cards and 12,361 links for position, printed text, hierarchy order and local navigation targets. I compared 2,184 shared-net rows and 4,400 markers with the listed connections. I also checked 15,544 plotted centres and reconstructed 15,961 pad positions from converted PCB files, including 11,981 pads on rotated footprints. The edge castellations are visible. On 639758 the VCC test pads on opposite faces project to a single point.

Across 356 README files I checked 337 header entries against 2,082 pin assignments. Across 16 boards I checked 197 ordered pixel links, 181 direct data connections and 13 resistor endpoints. Each LED link targets its own assigned block. The order comes from CAD input and output pins. The quarter-ring exposes 15 pixels and the MEMENTO ring follows the eight odd references. These checks cannot establish assembled continuity.

The 178 embedded schematic images decoded and all 4,075 reference positions were within sheet bounds. I checked that the 26 source overlay notices were visible. The lead handled browser interaction. This review covers local presentation only. It makes no judgement about hardware, remote hosting or electrical acceptance.

Elapsed time from the first automated check to the last hash pass was 1,542.1 seconds, including waits and retests.
