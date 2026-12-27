# Hardware/Gram Piano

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

OOMP matched **5 of 36 eligible references (13.9%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERYAA-KIT | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| BAT2 | BATTERYAA-KIT | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C3 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C10 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| LED1 | Red | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED2 | Red | LED5MM-KIT | Component family was inferred, but package size was not. |
| R1 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | 10K | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R5 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R6 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R7 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R8 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R9 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R10 | 330 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R11 | TRIMPOT-PTH-KNOB | 3386U | PCB pad count or mounting type conflicts with the inferred part. |
| R12 | 330 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R14 | 10K | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R17 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R18 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R19 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R20 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R21 | 2M | AXIAL-0.4 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | TAC_SWITCHPTH | TACTILE-PTH | No supported OOMP component family could be inferred. |
| SP1 | SPEAKERPCB_MOUNT | PCB_MOUNT_SPEAKER | No supported OOMP component family could be inferred. |
| U3 | ATMEGA328P_PDIP_EZ | DIL28-EZ | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Gram_Piano)


<!-- catalogue-blocks:start -->
## Functional blocks

D2 fans out through thirteen resistors including the ISP signals on J1. JP9 takes serial and DTR while JP1 links its supply. R11 sets A3. The XTAL2 pad is a singleton. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 103 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, JP3.3, RX-I, TX-O · connects to U3 ATMEGA328P_PDIP_EZ / C2 0.1uF |
<!-- catalogue-blocks:end -->
