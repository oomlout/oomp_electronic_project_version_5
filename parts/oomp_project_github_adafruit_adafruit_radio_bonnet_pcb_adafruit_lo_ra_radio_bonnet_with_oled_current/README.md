# Adafruit LoRa Radio Bonnet with OLED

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

OOMP matched **16 of 24 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C8, C9 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC5 | APX803 | SOT23 | No supported OOMP component family could be inferred. |
| LCD1 | OLED 128x32 | UG-2832HSWEG02_WRAPUNDER | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | 6mm | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW2 | 6mm | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW3 | 6mm | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U4 | RFM69/9x | RFMHCW_SMT | No supported OOMP component family could be inferred. |
| X1 | uFL/SMA | SMA_EDGELAUNCH_UFL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Radio-Bonnet-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

U4 is marked RFM69/9x. Check the fitted module and SPI links. The OLED uses I²C and U1 supplies local 3.3V. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 216 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Antenna feed | ANT reaches U4 and X1. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B15) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Host rails | 5.0V, RPI_3.3V and ground. Keep RPI_3.3V distinct from the local regulator output. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Radio SPI | RFM_SCK, MOSI, MISO, select and reset reach U4 on the module side of the links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Radio DIO | DIO0 through DIO4 reach U4. DIO0–2 have Pi links. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi radio and OLED buses | Radio SPI and OLED SCL and SDA share the Pi rows. Check the fitted radio and links. |
<!-- catalogue-blocks:end -->
