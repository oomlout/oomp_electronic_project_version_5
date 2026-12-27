# Wave L visual review

I inspected all 26 contact sheets, 121 rendered PDF pages from 86 boards and all 242 source sheets. The [review record](L-visual.json) lists the samples, files, hashes, exceptions and timings by board. The sample includes every flagged board. The lead checks browser interaction separately.

## Schematic sheets

I rendered each numbered PDF page and compared its WebP bytes with the offline viewer. All images matched. I inspected a high pin count symbol on each of the 225 populated sheets. I also compared 8,672 source placements with the analysis, checked the viewer positions and looked for clipping at 20,613 schematic label and symbol coordinates.

| Sheets without electrical placements | Board and page | Source check |
|---|---|---|
| 5 blank pages | fa5936, 5217e7, 52d1e8, 358d68 and f8ee81 page 2 | No ink or netlist symbols |
| 1 title frame | 6839c7 page 2 | Drawing fields only |
| 7 notes pages | 10a0b7, 63cfd7, c82784, b2b6b3, 231741, d245e1 and d5a61f page 2 | Six reference sheets and one change log |
| 4 graphics and hierarchy pages | 049b61, f97338, a452a8 and ac0d97 page 1 | Pinless graphics, mechanical symbols or sheet outlines. Electrical symbols appear on later sheets. |

The saved schematics already have overlapping labels in places, including U2 on Motor HAT sheet 2 and JP1 on Battery Block sheet 1. Enlarging a page preserves those overlaps. Use the pin list to distinguish contacts.

## Diagrams and links

I checked 1,112 diagram pages, 6,421 block cards, 9,299 matrix markers, 36,961 hierarchy links and 608 header entries across all boards. I verified the entries in both README files for each board. I compared every preview PNG with the corresponding PDF page and contact tile. An independent coordinate transform covered 36,686 pad centres including 25,969 on rotated footprints. The largest difference was 0.000066 mm.

Long lists use ellipses on 12 reference rows and 4,063 port rows. The viewer retains the complete entries. 19 boards show source warnings and 21 use an analysis overlay. These are evidence limits. No hardware was tested.

## Corrections and rechecks

I checked the revised JP2 tables in both README files on `9ea8de`, `4be990`, `f8ee81` and `f86e88`. Each lists the SPI, I²C and GPIO functions for 20 lands. Red Five retains the two unassigned lands at position 3. The Artemis pages identify JP14 as USB solder pads.

I inspected all ten revised barrel jack cards and their opening pages. Stepoko JP6 appears on page 18. The four Crickit X2 cards retain the 2.1 mm source value. Free So C2 JP18 appears on page 10. The RedBoard J3 cards appear on pages 11, 12 and 9 for the two ESP32 boards and the RP2350. The XRP J1 card appears on page 15. All 14 presentation findings are resolved.

The KiCad files confirm 17 additional unit placements beyond the cached netlists on `16958c`, `6efdcc`, `c6430b`, `1ea811`, `c32ede`, `c8cbe4` and `f478e0`. Logomatic R18 through R20 lie beyond the board outline in the source. The [G12 recheck](L-prior-visual.md) covers the two earlier Flora boards separately.

## Samples

| Sheet | PDF pages checked by script | Boards opened | Observation |
|---|---:|---:|---|
| [L01](../contacts/L01.png) | 6 | 2 | The charger shows separate V+ and +5V nets. Its second schematic page holds just a title frame. The XMega headers occupy the second sheet. |
| [L02](../contacts/L02.png) | 13 | 2 | The Feather USB host keeps its RESET and clamp return warning across two lines. Its second schematic page is white. The CAN shield ends at TP2 on CAN_TXD. |
| [L03](../contacts/L03.png) | 14 | 3 | The Servo HAT and Bonnet distinguish 40 and 80 host lands. Their shortened jumper lists remain complete in the viewer. The Motor HAT ends at TP5 on A0. |
| [L04](../contacts/L04.png) | 7 | 3 | The template root contains a frame, four fiducials and two logos. J1 and J2 appear on sheet two. The ADC block identifies both terminal pairs on the second PDF page. |
| [L05](../contacts/L05.png) | 28 | 3 | The Proto Pedal keeps the full grid on page 18. TP7 is ground despite its Out Ring label. The Lily Pad sew tabs fit the rounded outline and the second sheet is blank. |
| [L06](../contacts/L06.png) | 12 | 2 | The AS7265x flash capacity warning remains on page four. Pioneer J1 shield pads P$1 and P$8 share a centre on opposite faces. |
| [L07](../contacts/L07.png) | 25 | 4 | The Nano and ESP32 each have a second reference sheet. The MP3a last page separates TRIG4, TRIG5 and VIN with the channel warning still visible. |
| [L08](../contacts/L08.png) | 34 | 3 | The MicroMod overlay note fits below the six-pixel chain. The MP3 Trigger has separate left and right selectors and Papa Soundie retains the flash warning at B55. |
| [L09](../contacts/L09.png) | 25 | 4 | The Adalogger and USB Host both have blank second schematics. Their B6 cards distinguish the microSD socket from the TPS61023 boost. The Grand Central final page keeps FB2 separate from L1. |
| [L10](../contacts/L10.png) | 31 | 3 | The Macro Pad shows the IC1 AHC and 74HCT1G125DBV conflict on both the pixel and test contact pages. The two Artemis views distinguish the Nano and Thing Plus pad arrangements. |
| [L11](../contacts/L11.png) | 40 | 3 | The Black and Red ATP pages distinguish open and grounded JP13 positions 7 and 8. Red ATP ends at TP3 with its source notice and has a blank second schematic. |
| [L12](../contacts/L12.png) | 31 | 4 | The Artemis Nano final page maps five separate tests. The Red V notice distinguishes SWD from the AVR marking and the LoRa page retains the RF caution. |
| [L13](../contacts/L13.png) | 25 | 2 | The Base Block keeps the FT231X-S and FTS31XS-U discrepancy visible. Red Five shows J4, JP13 and JP2 together and ends with four test contacts. |
| [L14](../contacts/L14.png) | 53 | 4 | The Lily Pad Dev second sheet contains revision notes. MEMENTO ends with paired BOOT/SHUTTER and RESET contacts. The Py Gamer light sensor caution fits on a second line. |
| [L15](../contacts/L15.png) | 36 | 3 | The Logomatic page shows R18 through R20 beyond the right edge and calls out the controller discrepancy. Voice Bonnet ends with FB3 and a separate stereo jack note. |
| [L16](../contacts/L16.png) | 21 | 4 | All four second sheets contain reference text. Pico ends at TP9 with separate ground, QSPI select and clock rows. The ESP32S3 shows two USB configurations. |
| [L17](../contacts/L17.png) | 71 | 2 | The Qwiic Tsunami keeps both U3 variant codes visible through page 31 and labels TDI and TDO separately. The other Tsunami names ATSAMS70N20A-AN and flags the bead ratings. |
| [L18](../contacts/L18.png) | 88 | 4 | The Neo Trellis warning names both IC1 logic families on page 27. SWCLK and SWDIO have separate rows there. The Stepoko view fits all three drive banks. |
| [L19](../contacts/L19.png) | 94 | 4 | The EVK identifies the L-band assembly option through page 46, where B271 is the sole serial test contact. The two Facet maps show different component populations. |
| [L20](../contacts/L20.png) | 78 | 4 | The Asset Tracker last page separates RTS1 and SARA_SDA_1.8V. The Fruit Jam footer names the regulator, diode and ESP conflicts on the second line. |
| [L21](../contacts/L21.png) | 47 | 3 | The two Crickit maps have distinct central pad rows inside similar octagonal outlines. Bluefruit keeps its circular sew tabs and the separate microphone bus note. |
| [L22](../contacts/L22.png) | 46 | 4 | The Crickit HAT has paired Pi lands. The microbit version ends with the eFuse and three test contacts. Both Py Portal footers retain the light sensor conflict. |
| [L23](../contacts/L23.png) | 57 | 4 | Purpletooth U1 appears on all three sheets. Its diode caution remains visible on page 15. The Monster board separates the two TFTs, and UDB5 identifies both GPS options. |
| [L24](../contacts/L24.png) | 63 | 4 | The Auto p HAT closes with separate SCL and SDA contacts. The full mosaic-T title fits. Brain Craft retains the supervisor warning and Free So C2 identifies target and debugger separately. |
| [L25](../contacts/L25.png) | 66 | 4 | The RedBoard H1 label covers 32 lands for 30 pin names including three ground lands. The PoE final page keeps the two USB supplies separate. OBD II UART shows IC3 units on two sheets. |
| [L26](../contacts/L26.png) | 101 | 4 | The XRP controller root shows four child sheets. Both Bus Pirate roots preserve the sheet hierarchy. Their first pages identify the pixel chain and the component identity warning. |

## Timing

The checks ran from 02:30:52 to 03:08:51 UTC on 27 December 2026. The 2,279.1 seconds include waits for generation. The JSON records measured times for each stage.
