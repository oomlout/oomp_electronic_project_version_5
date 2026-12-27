# Wave J visual review

I inspected all 27 contact sheets and opened 189 PDF pages from 138 boards, including the flagged examples. The final static checks covered 999 pages on all 319 boards. The [review record](J-visual.json) includes the queue and artifact hashes, checked pages, findings and timings.

## Corrections and source limits

- I rechecked 55 new header entries across 54 boards and revised labels on another 13 boards. The revised tables link to the corresponding viewer blocks and identify the exposed interfaces. The review record lists each affected board.
- **8a2c27** The initial J05 sheet omitted Papilio VGA Wing after grouping failed. The rebuilt sheet includes the board in position seven. Both PDF pages show the RGB resistor pairs, sync paths and Wing connectors.
- **92bf95** The Datalogger Shield footer cut off the D7 and D8 conflict after “while converted co...” on all four pages. All four revised pages distinguish the exported D7 and D8 merge from the separate copper nets and point to the complete analysis.

The exported diagrams retain 47 source overlay notices. The 12 boards with source limitations are `252661`, `7380fd`, `127d1a`, `7658cb`, `5e1955`, `5b44ab`, `f142cf`, `2f7a11`, `07361c`, `7bcdbe`, `9b7230`, `92bf95`. These cautions describe the evidence available for electrical review. They remain visible in the PDFs.

Long lists use ellipses on 5 reference lines and 1,416 shared port lines. I checked the complete lists in the local viewer data. Pad centres extend beyond the rectangular bounds of the recorded outline on `2bf1b3`. The plotted views include the mapped centres.

## Samples by batch

| Contact sheet | Boards | PDF pages | Boards opened | Visual observation |
|---|---:|---:|---:|---|
| [J01](../contacts/J01.png) | 12 | 24 | 5 | The Mini TFT mismatch between 0.9 and 0.96 inch is visible, including on the B19 page. The LCD Shield carries its binary-source warning. The LMV358 reference list continues in the viewer. |
| [J02](../contacts/J02.png) | 12 | 23 | 3 | The EYESPI BFF castellations sit visibly on both edges. The Photon OLED and Pi Beret show the source overlay notice. The OLED page keeps the D2/MISO caveat. |
| [J03](../contacts/J03.png) | 12 | 17 | 4 | The HTU31D reset resistor continues on page two. The IR receiver drawing keeps the crossed OUTH and OUTV names and the switch selection. Trust M and MSA311 display their device conflicts. |
| [J04](../contacts/J04.png) | 12 | 16 | 2 | PCT2075 separates address selections from bus access and keeps JP2 on the second page. The Pixel Shifter shows the inverted data path separately from the buffer. |
| [J05](../contacts/J05.png) | 12 | 32 | 4 | The regenerated VGA Wing shows the three resistor pairs, sync resistors and separate host controls. The Lu Mini map keeps the twenty-pixel ring visible through B28. Simon Says PTH retains its source warning. |
| [J06](../contacts/J06.png) | 12 | 26 | 2 | The Eyes Bonnet assigns SPI0 CE0 and SPI1 CE2 to separate pairs of displays. Ardu Sensor Shield keeps its reset switch on page four and distinguishes A2 from the bar graph inputs. |
| [J07](../contacts/J07.png) | 12 | 25 | 2 | The RGB Matrix Shield keeps JP4 pin 8 and the separate E contacts in the overlay warning. Relay Wing shows a single coil sink and the selectable relay links. |
| [J08](../contacts/J08.png) | 12 | 30 | 3 | The Teensy Adapter lists JP9 as ISP with MISO, MOSI and reset. The Nano Qwiic Shield notes the missing RESET group. The MyoWare board identifies the paired prototype contacts. |
| [J09](../contacts/J09.png) | 12 | 28 | 4 | The ADS1115 title and ADS1015IDGST CAD marking remain visible together. The MIDI Shield keeps switches and reset on page four. The CC3000 distinguishes routed and optional antenna parts. |
| [J10](../contacts/J10.png) | 12 | 27 | 4 | The three INA3221 shunts and MPR121 electrode tabs remain distinct. Both the first page and B19 page show the camera warning naming OV5640 and OV2640. |
| [J11](../contacts/J11.png) | 12 | 32 | 3 | The scanner and BC127 warn of converted-source differences. PCA9546 keeps the individual SDA and SCL test contacts distinct on page four. |
| [J12](../contacts/J12.png) | 12 | 33 | 3 | Qwiic Mux separates channel pull-ups and carries the reset bias through page seven. Qwiic GPIO preserves the crossed pull-up names. The Flex Glove diagram shows both outline pieces. |
| [J13](../contacts/J13.png) | 12 | 28 | 3 | The Qwiic Bus Midpoint lists the buck and its feedback separately from the differential buffer. The Simblee overlay preserves the FACTORY connection and R2 receive path. |
| [J14](../contacts/J14.png) | 12 | 40 | 11 | The TFT Feather Wing retains its split TFT and card selects on page nine. The OLED Bonnet and Feather Wing show separate power stages and reset circuits. |
| [J15](../contacts/J15.png) | 12 | 54 | 11 | The TFT touch shield flags the 1.28 versus 2.8 inch conflict. The Radio Bonnet keeps the RFM69/9x variant visible and the 480x320 Feather Wing retains TP9 on page nine. |
| [J16](../contacts/J16.png) | 12 | 60 | 12 | The NeoPixel Wing keeps the detour through LED25 and LED26 in its warning on page eleven. The two Motor Shield versions show separate pad layouts and binary-source limits. |
| [J17](../contacts/J17.png) | 12 | 41 | 2 | The PWMServo diagram specifies PWM0 through PWM7. Ludus Proto Shield carries the motor indicators on the first page and the four remaining test contacts on page nine. |
| [J18](../contacts/J18.png) | 12 | 30 | 3 | The MCP23017 warning identifies GPB0 at JP6.1 and its export collision with GPA0. The two NeoPXL8 wings show separate TCC and option link names. |
| [J19](../contacts/J19.png) | 12 | 50 | 6 | The CH552 Type A note keeps both F1 terminals on +5V. Lu Mini’s 60-pixel ring remains visible on page twelve with D60, the final bypass card and the pad map. |
| [J20](../contacts/J20.png) | 12 | 51 | 5 | The Controller Bit shows button returns on page one and BTN_B at TP9 on page six. The PowerBoost warning names the slot pads. The Photon overlay distinguishes VBAT and VIN. |
| [J21](../contacts/J21.png) | 12 | 46 | 12 | Both Ultimate GPS Feather Wings retain their reset names and crossed TX/RX warnings. GPS Shield shows the switched serial path, card bus and reset on page seven. |
| [J22](../contacts/J22.png) | 12 | 54 | 7 | The ISM330DHCX title and LSM6DSOX device warning are visible together. The ESP32 GPS and environment shields retain the full B1 part descriptions under short headings. |
| [J23](../contacts/J23.png) | 12 | 52 | 8 | The two MPR121 shields have different orientations and regulator labels. The GPIO Expander Bonnet retains the GPB0 versus GPA0 warning and the VS1053 wing flags the left and right channel mapping. |
| [J24](../contacts/J24.png) | 12 | 35 | 3 | The Joypad Wing shows selectable host links. Both Quad Wing orientations preserve four host rows. MikroBUS distinguishes the logic regulator, charge and USB-C resistor branches. |
| [J25](../contacts/J25.png) | 12 | 69 | 6 | The Weather Shield lists the three weather inputs and clamp branches. The Proto Shield Kit carries SW2 and the programming port through B98 on page seventeen. |
| [J26](../contacts/J26.png) | 12 | 50 | 6 | The Voice Box retains its full gain description despite a long reference row. The WiFly and Datalogger shields show binary-source limits. The Datalogger footer identifies D7 and D8 on every page. |
| [J27](../contacts/J27.png) | 7 | 26 | 4 | The MP3 shield preserves the BAT60A versus BAT54W conflict and unconnected J5. ADS1219 shows the selectable A0 and A1 links and the VDDA jumper. |

## Checks and scope

Every first-page PNG matched a fresh render of its PDF and the corresponding contact tile in frozen queue order. I checked 5,162 cards and 30,676 printed hierarchy links for text, position and local navigation targets. The diagrams carry 5,374 shared-net rows and 9,527 coloured markers. I checked their block assignments and compared 34,141 plotted centres with the analysis. I reconstructed 35,211 component pad positions from converted PCB files, including 20,957 on rotated footprints.

I compared 1,222 header entries and 12,519 pin assignments with the functional sections of 638 README files and their local links. I checked 156 addressed pixels and 149 direct data links across 7 boards. The embedded viewer data matched the local JavaScript files, including 34,125 terminals. I checked the bounds of 7,927 schematic placements on 319 embedded sheets.

The visual review took 3,069.4 seconds from the first static batch check to the final hash pass, including waits and retests. The lead handled browser interaction. This review covers local presentation. It does not establish remote availability, electrical acceptance, assembly or hardware operation.
