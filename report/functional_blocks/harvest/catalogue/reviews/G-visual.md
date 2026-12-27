# Wave G visual review

I inspected the 15 contact sheets and 162 preview pages from 112 of the 212 boards. The [review record](G-visual.json) lists the pages by board, file hashes, earlier checks and final results. The sample includes every board with a source warning, a source overlay or pad centres beyond the outline bounds.

## Static checks

* All 212 first-page PNGs matched the rendered PDF pixels. I checked the corresponding contact sheet tiles in queue order.
* On 637 PDF pages I checked 3,254 cards, 19,662 ordered hierarchy links and their text regions, 23,293 mapped pad centres and 5,850 coloured markers in 3,493 shared-net rows. All 29 shortened row labels retain distinct identities on their pages. Long notes and lists can end in ellipses. The underlying records preserve the full strings.
* I reconstructed the placement of 23,989 component pads from the converted PCB, including 16,394 on rotated footprints. I allowed one origin offset per board. The largest coordinate difference was 0.000100 mm.
* I checked both READMEs for each board, matching 414 header rows to the assigned blocks and 2,670 pin records. The embedded HTML data preserves the card titles, descriptions, references and shared nets.
* I decoded 212 embedded sheet images and checked 5,681 reference positions against the sheet bounds. Two references have no recorded position.

## Findings and limits

The eleven presentation findings passed retest. The iCufflinks drawing now flags a fragment. Both pedal diagrams explain that RV1 through RV5 lie outside the source rectangle. The example also identifies the Teensy placeholder. All three diagrams retain source positions and suppress suspect dimensions. The slightly outlying edge pads on the KB2040 and Pro Micro follow their footprints.

The Serial LCD Kit names the analog channels, Teensy View distinguishes the OLED data and clock options and the Neo Driver identifies JP3 as LED data and power. All three bus names are visible on the Bluefruit Feather Express, Open Segment and both Qduino Mini boards. The EL Escudo headers now identify eight separate channels.

The two PIR pages retain the K5 check in their notes. Their earlier unassigned BOM messages are recorded separately. On the Brain Machine and TV-B-Gone, HYPHEN0 lacks a recorded schematic position. Their ground discrepancy remains in the PDF and analysis. These limitations require electrical review.

After the separate Py Ruler membership correction I rechecked the G07 contact sheet, all three 4ccab6 pages and the offline viewer data. Both formats now have 18 blocks and 109 terminals. The viewer note accounts for 33 printed package samples and 155 unconnected pads. The PDF shortens this note. None of the 33 sample references appear among the viewer’s electrical items.

## Preview observations

| Batch | Inspected boards | Pages | Observations |
|---|---|---:|---|
| [G01](../contacts/G01.png) | 5abc24 94dc81 c29c2f d66e53 8499d8 997a33 71320b 7fafdc | 9 | The Keybow cards distinguish JP6 I²C from JP7 SPI. On the USB gauge the X2 and X3 cards show distinct D+ and D- nets shared by both connectors. |
| [G02](../contacts/G02.png) | e7ebc1 df672c b41db7 a16cb4 b5deec b8852d c6a3c4 31c2ca faafa7 | 14 | The Tiny Programmer retains its USB orientation warning alongside the reset and programming rows. The Lily Twinkle sew-tab list is shortened on the diagram. |
| [G03](../contacts/G03.png) | c34e50 177d20 dd9bc6 b247a9 e75939 90b2e4 14b339 f923a1 9dd640 | 9 | The Neo Driver separates V+ output contacts from its pump rail. The ATSAMD09 page distinguishes SWD debug on JP1 from GPIO on JP3. |
| [G04](../contacts/G04.png) | ae0438 b2ff23 dd3878 fd40db 4c8425 9df1fd | 11 | The USB serial LCD has two footer lines separating the source overlay notice from the IC2 discrepancy. The DVI adapter keeps SCL and SCL_5V distinct. |
| [G05](../contacts/G05.png) | ee2afd b2ad74 a3a917 69c69d d2c3a7 e2d77b 137e36 91c64b | 12 | The ESP8266 Feather lists I²C and SPI on JP3, SPI and UART on JP1. The 32u4 Basic keeps JP3 enable and battery access in the note. |
| [G06](../contacts/G06.png) | 44a005 5c9f01 41dd64 35afdc f501be 4f26bd 1f2a53 e5aa26 4b4266 | 12 | The two Teensy adapters differ in their VBAT notes. The KB2040 labels the edge rows as castellated. The ESP32 retains its bridge identity warning. |
| [G07](../contacts/G07.png) | 400ede 80430a 31f146 4ccab6 6cb89c 4edbf9 2b4cf7 a4d0c8 ca1156 673278 29a3fd | 16 | The two Pro Trinkets expose A6 and A7. The ATtiny85 variants show separate input and battery contacts. |
| [G08](../contacts/G08.png) | 761f00 7ed2bc e43785 bf542b e11881 e43d58 b6d224 a8a860 ab207e c07e74 99532e c201c3 | 19 | The Menta footer separates the overlay from 107 copper-only groups. The two binary projects identify the -0 and HYPHEN0 conflict before the footer ellipsis. |
| [G09](../contacts/G09.png) | 0a443d 683280 32d0db c5c9af 16af89 bda88a e4f940 | 12 | Mr Roboto separates the conversion notice from its boost-device discrepancy. The Gram Piano map retains the paired cells and key resistor group. |
| [G10](../contacts/G10.png) | 8682bf 8cdc26 fa74d4 4eefaa 161b11 f5e937 ef4e7d 501c71 | 12 | Both Qduino variants identify I2C, SPI, UART and GPIO on JP4. Only fa74d4 carries the source overlay. Red Board page ten lists six ground contacts. |
| [G11](../contacts/G11.png) | 67fd51 605436 d70410 5fa4ef 4f49e0 6b229a 9e3c8c cdf6ac f3be7c 43bf0b ac050a | 17 | EL Escudo pages three through five identify channels A through H. The next card shows the control header. The Micro View footer retains the regulator discrepancy. |
| [G12](../contacts/G12.png) | 9c99c2 6a95c0 f05299 ca26dd 510018 | 5 | Flora mainboard 2 keeps the MiniB and Micro USB discrepancy on a separate line below the overlay notice. The Geiger Counter separates the high voltage rail from the pulse output. |
| [G13](../contacts/G13.png) | caf987 7c6de6 0b3ba5 29ad9a | 4 | On picodvi the footer identifies J1 pin 5 and the missing board pad. Both HX711 boards identify the channel A filter. The ESP32 headers distinguish supply and reset. |
| [G14](../contacts/G14.png) | 3f0d33 72f6a9 f8cbcd | 6 | The MQ214 and MQ9 titles retain project designations while the sensor card says MQ-X. The MQ9 qwiic source uses the easyC-SMD symbol. K2 is labelled UPDI. |
| [G15](../contacts/G15.png) | 03080f ff2e08 | 4 | Both ultrasonic boards show the trigger and echo lines on K1 with the compatibility caveat. The second page shows K3 on 3V3 and UPDI. |

## Timing and scope

The first automated check through the final hash pass took 1435.0 seconds including waits. PDF and preview checks took 171.3 seconds, matrix checks 94.5, sample rendering 42.3, PCB transforms 23.4, header and text checks 25.9 and embedded image checks 15.5. Stages overlapped.

I checked the local static presentation. Browser interaction and electrical review are separate. Remote URL availability and hardware behaviour were outside this review.
