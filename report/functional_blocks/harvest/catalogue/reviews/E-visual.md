# Wave E visual review

All eight rendering findings passed retest. I inspected nine contact sheets and all 139 pages of 54 sampled boards. The samples include all 12 boards labelled partial, the boards with source overlays and all fourteen changed records. The [per-board review](E-visual.json) records the final hashes and earlier results.

## Corrections verified

* The converted schematic warning now leads the footer on fc2ba5, 6f4016, 00ebb6, 5c502f and 4e1154. The first pass cut off the warning on all seven pages.
* Both pages of the 2f6968 jig now separate the overlay notice from the evidence conflict. The text names NEO-M8P and Spectral Triad SEN-15050. The fixture identity still needs checking.
* The first two pages of each RTK Facet connector, 8bb00f and 173bc5, had two identically abbreviated serial rows. Both now print EXTERNAL_SERIAL1_RXI and EXTERNAL_SERIAL1_TXO in full.
* The USB minus and plus cards on 597d60 and 7ffbf1 link to communication/usb_filter/single_rc following the navigation audit. The USB cards occupy B1 and B2 on the first board and B2 and B3 on the second.

## Scope and limitations

I checked 399 PDF pages across 170 boards, 2,018 block cards, 12,389 mapped pad centres, 3,908 markers in 2,179 shared net rows and 12,090 ordered links and their text regions. First-page PNGs match the rendered PDF pixels. All contact tiles match the scaled PNGs. Hashes were checked again after the repairs.

Pad centres are front projections. On b260b6, SJ1 pad 2 and U1 pad 1 share a projected position. The plots alone cannot distinguish stacked contacts. Long port lists and notes use ellipses. See the full analysis for complete values. The source warnings remain separate from this presentation review. Browser interaction, remote link availability, circuit acceptance and hardware testing are outside its scope.

## Sample observations

| Batch | Sample IDs | Pages | Observations |
|---|---|---:|---|
| [E01](../contacts/E01.png) | 0fbea0 2ca178 fc2ba5 ede1f3 b260b6 6f4016 00ebb6 b685e6 | 14 | The DS1307 revisions show different crystal labels and rail links. B17 ends the DVI Sock test contacts on page three. The PCF8591 pattern uses analog_converter. |
| [E02](../contacts/E02.png) | ce29e4 5c502f fcfd4b 4e1154 542366 | 7 | The DVI and USB-C plug pages show the source overlay warning. The RS485 R4 termination value conflict repeats on both pages. The TCA9548A multiplexer has two pages. |
| [E03](../contacts/E03.png) | 46bc39 200d87 acfa90 901b1b d4e9a3 | 9 | The Flora JST singleton has three dots and an evidence caption. PIC, USB bridge and BLE identity conflicts remain visible across all pages. |
| [E04](../contacts/E04.png) | ba2df0 2f6968 d20234 f4dbc1 | 8 | The Lily Pad B2 card shortens the sew tab list. The SD sniffer edge contacts sit on the narrow end. The spectral board C1 issue repeats through B16. |
| [E05](../contacts/E05.png) | 3fe99a 597d60 1c4eea ef6f1a 3b9910 | 16 | The FT232H original shows the MiniB and USBMICRO mismatch. The Bluefruit title and U3 warning retain both device identities. Si5351A has three coaxial cards. |
| [E06](../contacts/E06.png) | 33555c dc5b34 411239 b078c7 e1d9e5 8be6d6 bb6eef | 21 | The prototype sheet counts only 26 header terminals. The CAN sheet warns on all five pages. The HSTX DVI variant adds a header at B10. |
| [E07](../contacts/E07.png) | 3bc986 7ffbf1 8702d6 bb189d 449334 | 12 | The GNSS panel shows six sections with distinct FEED labels. CH9102F retains the conflicting symbol and label in the footer. The RFID reader warns about the conversion. |
| [E08](../contacts/E08.png) | 12e84b 8bb00f df1f47 81b635 a5d2cd 565307 e73d07 87ed09 e972c7 | 31 | R4 and R5 on e972c7 read 22Ohm. The XBee regulator warning continues through B28. Separate markers for the shared serial links remain visible on both connector pages. |
| [E09](../contacts/E09.png) | 868e97 dcd7eb fad230 f7d9d3 c9636b 173bc5 | 21 | The memory identity warning appears on all three EEPROM pages. The pt1 hub ends at B30. The DAN-F10N map contains 228 pad centres for 180 schematic terminals. |

## Timing

From the first automated pass to the final hash check, 707.1 seconds elapsed including waits. PDF and preview checks took 86.8 seconds, matrix and link checks took 44.7 seconds and sample rendering took 161.6 seconds. Timings include retests. Some stages overlapped.
