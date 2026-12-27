# Adafruit Ethernet FeatherWing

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

OOMP matched **33 of 41 eligible references (80.5%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_6_8_nano_farad`](https://oom.lt/electronic_capacitor_0603_6_8_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8, C9, C10, C13, C15 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C12, C14 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_12400_ohm`](https://oom.lt/electronic_resistor_0603_12400_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R7, R8, R15 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9, R10, R11 | 4 | [`electronic_resistor_0603_49_9_ohm`](https://oom.lt/electronic_resistor_0603_49_9_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U$1 | W5500 | LQFP48 | No supported OOMP component family could be inferred. |
| X1 | RB1-125BAG1A | RJ45_PULSEJACK | No supported OOMP component family could be inferred. |
| Y1 | 25MHz | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Ethernet-FeatherWing-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

Verify RB1-125BAG1A vs J0026D21BNL. IC1 gates MISO under CS. SJ1–3 set PMODE. SW1 resets the host.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 196 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B18) | Feather Ethernet controller | MISO_MCU, MOSI and SCK carry Ethernet controller traffic alongside power and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | SPI and control | MISO_MCU is gated through IC1. SCK and MOSI go to the W5500. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Ethernet control | CS, IRQ and RESET reach the W5500. SJ4 can connect CS to the host. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | Feather supply | VBAT and USB reach MS1 on separate nets. |
<!-- catalogue-blocks:end -->
