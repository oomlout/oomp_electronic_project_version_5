# Hardware/SparkFun_Polar-HeartRate

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **24 of 31 eligible references (77.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_9_pico_farad`](https://oom.lt/electronic_capacitor_0402_9_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9, C11, C14 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R5 | 3 | [`electronic_resistor_0402_750_ohm`](https://oom.lt/electronic_resistor_0402_750_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$13, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 500mA-PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | 32kHz | CRYSTAL-32KHZ-SMD_EPSON_MC146 | Component family was inferred, but package size was not. |
| U1 | RMCM01 | RMCM01 | No supported OOMP component family could be inferred. |
| U2 | PIC16F913 | SO-28W | No supported OOMP component family could be inferred. |
| U3 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U10 | PIC-ICSPPTH | MOLEX-1X6 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Polar_Heart_Rate_Monitor_Interface)


<!-- catalogue-blocks:start -->
## Functional blocks

RMCM01 HR reaches PIC RB0 through R4. R2 joins PIC RST to receiver RESET. PIC TX is RX at JP2 and the FT232. SJ1 separates PIC RX from USB-TX despite the NC name. SJ8 and SJ9 can ground programming lines. R9 spans 3.3V and GND. Forty-four via groups lack terminals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 137 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | PIC serial interface | RX shares PIC TX and FT232 RXD. TX reaches PIC RX and can link to USB-TX through SJ1. Pins 1 and 2 carry 5V and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | PIC analog and digital access | AN0 through AN3 reach U2 RA0 through RA3. P0 and P1 reach RC0 and RC1. Pins 7 through 9 carry 3.3V, 5V and GND. |
| [U10](oomp_normalized/presentation/functional_blocks.html#B12) | PIC programming | PGC, PGD and VPP reach U2 and share the PGC and PGD lines with SJ8 and SJ9. Pins 4 and 5 carry GND and 5V. PGM is unassigned. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.4 | RX | U2.17 (TX/RC6/SCL), U3.5 (RXD) | — | 53.56 |
| JP2.3 | TX | SJ1.2, U2.18 (RX/RC7/SDA) | — | 60.78 |
| JP3.1 | AN0 | U2.2 (RA0/AN0) | — | 14.45 |
| JP3.2 | AN1 | U2.3 (RA1/AN1) | — | 13.92 |
| JP3.3 | AN2 | U2.4 (RA2/AN2) | — | 13.40 |
| JP3.4 | AN3 | U2.5 (RA3/AN3) | — | 12.87 |
| JP3.5 | P0 | U2.11 (RC0) | — | 14.98 |
| JP3.6 | P1 | U2.12 (RC1) | — | 14.45 |
| U10.2 | PGC | SJ8.2, U2.27 (RB6/PGC) | — | 20.69 |
| U10.3 | PGD | SJ9.2, U2.28 (RB7/PGD) | — | 24.93 |
| U10.6 | VPP | U2.1 (MCLR/VPP) | R6 10K to 5V | 9.72 |
<!-- catalogue-blocks:end -->
