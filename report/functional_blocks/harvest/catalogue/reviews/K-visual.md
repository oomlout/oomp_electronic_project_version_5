# Wave K visual review

I inspected all 45 contact sheets, 368 rendered PDF pages from 158 boards and a schematic crop around a high pin count symbol on each board. The [review record](K-visual.json) identifies samples, timings, input hashes, corrections and results for all 223 boards. Browser interaction and electrical assessment are separate checks.

## Rechecks

- Ice Tube Clock and Monochron Ratt initially cut off lists of 260 and 173 diagnostics. The revised pages retain a readable battery and supply warning with a count and a pointer to the complete analysis. I inspected all twelve revised pages. Both boards remain partial.
- The revised K18 sheet includes Black Board and DA16200 after grouping failed. I checked their pad maps and links on the rebuilt sheet.
- Tapestry now identifies codec, SD and trigger test rows in both README files. W5500 FB2 retains its 470 ohm value and labels the 600 ohm match as a candidate. The two ESP32 TFT pages now ask which sensor was fitted. The S3 page also identifies the footprint mismatch.
- The Qualia Driver and Conway pages keep the source markings ATTINY85-20S and ATMEGA48-10PI and link to the respective controller families.
- The Mag Tag U1 heading and LG580P title now fit in full. The Charlie Plex Bonnet and Charlie Wing now identify 128 and 105 LEDs. I checked the LED symbols, A and C pins, printed labels and viewer data, then compared the separate 144-LED grid.

The [earlier wave review](K-prior-visual.json) covers ten additional ferrite corrections on eight boards, separate from the 223 Wave K projects. I checked all eight updated contact tiles and twelve page previews. The LSM6DS0 versus LSM6DSO and OV5640 versus OV2640FSL issues remain visible.

## Coverage

Automated checks covered 2,025 PDF pages, 11,575 block cards, 67,086 hierarchy links and 17,205 matrix markers. I compared the first page pixels with each PNG and its contact tile, checked the full viewer data against the analysis and verified 1,073 header rows in both sets of README files. A separate coordinate check covered 64,123 PCB pad centres, including 42,799 on rotated footprints.

The diagrams shorten 45 long reference lists and 7,073 port lists. The viewer retains complete lists. 51 boards have analysis warnings and 50 have source overlays. Their counts overlap. A visible warning records an evidence limit and does not resolve it.

Eight OSHCamp 2023 Badge capacitors lack unique schematic locations. The PDF points to all 36 diagnostics. The viewer keeps those references without assigning a position.

Mapped pads extend outside the recorded outline bounds on `f3ec36` and `95d659`. The Pro Micro RP2040 has castellated edge contacts. The Solar page flags D2 below the board.

## Samples

| Contact sheet | Boards | PDF pages | Boards opened | Observation |
|---|---:|---:|---:|---|
| [K01](../contacts/K01.png) | 5 | 51 | 4 | The NeoPixel ranges remain legible even where individual LED lists end in ellipses. Page 21 of the Snappable P Board ends at B125 and identifies open M10 rows. Both TS2012 cautions fit. |
| [K02](../contacts/K02.png) | 5 | 32 | 4 | The two VS breakouts show different project names above matching pad maps. Both identify the VS1053 value and VS1033 symbol in their warning. Lil Soundie retains its flash warning through the last page. |
| [K03](../contacts/K03.png) | 5 | 57 | 4 | Tapestry separates the analog and digital supplies. The sequencer ends at B124 with GND and VCC on the matrix. SIM800H versus SIM800L stays visible beneath the FONA 800 drawing. |
| [K04](../contacts/K04.png) | 5 | 31 | 4 | The wide Newxie drawing fits beside the block list. RX and TX appear on the final page with the module mismatch still visible. Both Pi TFT pages retain the reset device caution. |
| [K05](../contacts/K05.png) | 5 | 47 | 4 | The TFP401 footer identifies the conflicting X3 footprint. The NeoTrellis last page maps the reset and debug test contacts below the full 4 × 4 pattern. |
| [K06](../contacts/K06.png) | 5 | 47 | 5 | The 7-inch backpack preserves the wide outline and left-side cluster, while the LilyPad shows all circular edge contacts. ADIN1110 ends with the SPI test contacts. |
| [K07](../contacts/K07.png) | 5 | 67 | 4 | The Wing groups run through pixel 72 in signal order. The 8 × 8 display ends at 64 before the input and output contacts. The IS31FL3741 last page shows B151 and the full matrix. |
| [K08](../contacts/K08.png) | 5 | 45 | 4 | Both Neo Matrix drawings preserve the 8 × 8 spacing. Only the SK6812 page carries the WS2812B mismatch. The ATmega32u4 warning identifies the binary source limit. |
| [K09](../contacts/K09.png) | 5 | 38 | 4 | The two circular Playground layouts show distinct pad clusters around their sew tabs. The 8 mm versus 5 mm speaker caution persists on page ten. |
| [K10](../contacts/K10.png) | 5 | 32 | 5 | The two S3 TFT pages retain separate sensor and regulator cautions. On the longer FONA layout both the SIM800 variant and FM antenna part are identified in the footer. |
| [K11](../contacts/K11.png) | 5 | 38 | 3 | The DVI page shows the HPD divider separately from the resistor arrays. The final page keeps USB D+ and D− contacts distinct. The regular RP2040 warns about the flash package. |
| [K12](../contacts/K12.png) | 5 | 44 | 2 | The Prop Maker page gives the pixel driver its own block, and the final B61 contact maps USB D−. The Think Ink footer distinguishes the EPD and Feather SPI contacts. |
| [K13](../contacts/K13.png) | 5 | 42 | 2 | The RP2350 page preserves X2 as DNP beside the population warning. On page nine SWCLK, SWDIO and both USB contacts occupy separate rows. The Metro S2 map retains its tall outline. |
| [K14](../contacts/K14.png) | 5 | 57 | 2 | The Air Lift title names RT1011, while B6 shows IMX_RT1010. Both the opening and boot test pages call out that difference. The microSD page has its own controller and regulator rows. |
| [K15](../contacts/K15.png) | 5 | 44 | 5 | The Metro ends with boot and USB contacts. The QT Py S2 u.FL page distinguishes L2 as a zero-ohm link and C9 as a matching capacitor, separately from the connector. |
| [K16](../contacts/K16.png) | 5 | 42 | 3 | The RP2040 CAN page retains its CAN_CS and termination note. Both data contacts are distinct on page eleven. The binary-source warning appears beneath the Conway indicator matrix. |
| [K17](../contacts/K17.png) | 5 | 40 | 3 | Both clock footers identify the battery checks and point to the complete diagnostics. The Monochron notice names the two regulator sites. Both boards remain partial. |
| [K18](../contacts/K18.png) | 5 | 39 | 5 | The rebuilt sheet contains all five entries including Black Board and DA16200. The Black Board final page identifies TP6 as reset and preserves its source notice. |
| [K19](../contacts/K19.png) | 5 | 29 | 3 | The ESP8266 Thing Dev pair keep the FTS31XS-U versus FT231XS discrepancy visible. The final page distinguishes the DNP inductors from the reset bias and antenna. |
| [K20](../contacts/K20.png) | 5 | 22 | 2 | On both RP2040 and STM32 MicroMod pages, the edge contacts align with the board notch. Both RP2040 bypass capacitors on page five map to 3.3 V and GND. |
| [K21](../contacts/K21.png) | 5 | 48 | 4 | The RP2040 boards show the distinct Mikro BUS and Thing Plus lengths. The Artemis final page assigns TP8 and TP9 to separate contacts under the source overlay notice. |
| [K22](../contacts/K22.png) | 5 | 41 | 3 | The AzureWave landing pattern fits the full vertical outline. The Blynk sew tab list uses an ellipsis, while page twelve retains the DNP note, fuse and antenna. |
| [K23](../contacts/K23.png) | 5 | 33 | 4 | J3 and J4 castellations on the Pro Micro RP2040 extend 0.3 mm beyond each outline edge. Both outer rows are visible. The Thinga final page separates its three test contacts. |
| [K24](../contacts/K24.png) | 5 | 48 | 5 | The NINA and NORA layouts keep different pad grids visible at the top. On the Flying Jalapeno, F1 remains on its own page with two shared nets. |
| [K25](../contacts/K25.png) | 5 | 45 | 2 | MGM240 P retains both debug contacts on the last page. The Makey Makey pad map shows the large edge contacts, with crystal load and indicator rows to the right. |
| [K26](../contacts/K26.png) | 5 | 55 | 4 | The wavtrigger regulator warning fits on pages one and sixteen. The solenoid warning names D2 through D9, and the motor shield identifies both TB6612 drivers. |
| [K27](../contacts/K27.png) | 5 | 50 | 3 | Both test pads remain visible on the motor shield final page. The Kippah keeps its backlight warning and the Hallowing preserves the irregular outline and U4 package warning. |
| [K28](../contacts/K28.png) | 5 | 37 | 2 | The Ei Bot overlay notice and microstep note remain visible on page sixteen with TP6 and TP7. The IOIO board view leaves room for the rotated controller outline. |
| [K29](../contacts/K29.png) | 5 | 49 | 2 | The Lu Mini matrix shows the pad pairs around the grid and B85 on page fifteen. The Variable Load page shows the ground and sense nets alongside the load path. |
| [K30](../contacts/K30.png) | 5 | 31 | 4 | Two isolated pad markers appear below the Solar drawing, where the footer flags D2 outside the board. The F9 P carrier retains its U.FL versus SMA caution on page ten. |
| [K31](../contacts/K31.png) | 5 | 37 | 4 | The XBee development board separates the USB configurations. Its final page shows two transient suppressors. The Arduino shield retains its routing caution. |
| [K32](../contacts/K32.png) | 5 | 35 | 4 | The GPS ZED F9 K distinguishes wheel signals from USB. The 433 MHz radio warns about U4’s 915 MHz value both on the opening and final pages. |
| [K33](../contacts/K33.png) | 5 | 53 | 4 | The nearly identical radio layouts keep the 868 MHz conflict separate from the 915 MHz board. The GNSS MicroMod ends with five labelled contacts including PPS. |
| [K34](../contacts/K34.png) | 5 | 47 | 2 | The ZED F9 P and NEO D9 S combination has separate USB rows and separate SAFEBOOT contacts. The single F9 R page distinguishes the wheel inputs. |
| [K35](../contacts/K35.png) | 5 | 51 | 4 | The Mag Tag page shows PHOTOTRANSISTOR_PT19-315C in full beside U1. Both Fun House and Hallowing retain the sensor cautions. |
| [K36](../contacts/K36.png) | 5 | 55 | 4 | On Py Badge, LED2 output and LED3 input share the R9 pad. The pixel table identifies the DNP branch. The Matrix Portal page keeps both buffer and regulator cautions. |
| [K37](../contacts/K37.png) | 5 | 54 | 3 | The two carrier drawings distinguish camera and weather inputs below the pad maps. The Watershed final page separates the inductor, switching converter and 3.3 V test point. |
| [K38](../contacts/K38.png) | 5 | 58 | 3 | The magnetic tile retains the ADC conflict beside four separate Hall banks. The Bonnet shows LED symbols and separate address, Pi header and interrupt blocks. |
| [K39](../contacts/K39.png) | 5 | 51 | 4 | The Charlie Wing links the LED rows to lighting and ends with a bypass capacitor. Only the FONA adds the SIM800 caution to the logic family warning. |
| [K40](../contacts/K40.png) | 5 | 49 | 4 | The two ATP pages distinguish their parallel I²C rows. The logging shield ends with four contacts including separate GPIO and reset lines. |
| [K41](../contacts/K41.png) | 5 | 38 | 2 | The ESP32 power shield separates its three MC33926 devices and ends with the supply converter. The Top p HAT distinguishes the ATtiny and TFT. |
| [K42](../contacts/K42.png) | 5 | 42 | 3 | The OSHCamp badge summary identifies eight unresolved capacitor mappings and directs readers to all 36 diagnostics. The ZED-X20P title fits above the GNSS map. |
| [K43](../contacts/K43.png) | 5 | 40 | 4 | The full LG580P title including Qwiic fits on all nine pages. The reflow diagram retains the switch warning. OpenScale ends with reset and four contacts. |
| [K44](../contacts/K44.png) | 5 | 65 | 5 | The two Teensy variants retain their different notes despite matching patterns. The glasses outline and both lens openings fit page twenty-eight. Microtouch flags its binary source. |
| [K45](../contacts/K45.png) | 3 | 69 | 3 | The Reference Station groups the three USB configurations separately. VUSB2 is the sole contact on page thirty-six. The LTE board retains its GNSS and serial note. |

## Timing

The review ran from 01:29:55 to 02:20:53 UTC on 27 December 2026. Elapsed time of 3,057.8 seconds includes waits for generation and repairs. The JSON record separates measured stage timings. These checks concern the presentation of design evidence. No physical testing was performed.
