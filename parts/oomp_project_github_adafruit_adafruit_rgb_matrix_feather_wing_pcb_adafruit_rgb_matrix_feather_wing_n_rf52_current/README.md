# Adafruit RGB Matrix FeatherWing nRF52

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

OOMP matched **8 of 14 eligible references (57.1%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C6, C7 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP15 | Shrouded 2x8 | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| Q2 | AON7401 | POWERDI3333 | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| X1 | 2.1mm | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |
| X2 | 5.08mm | TERMBLOCK_508_1X2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-Matrix-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_feather_wing_pcb_adafruit_rgb_matrix_feather_wing_n_rf52_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [parallel](../../navigation/board_pattern/display_breakout/parallel/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit RGB Matrix Feather Wing n RF52 modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Matrix regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_922455](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_922455/README.md) | [IC2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Mosfet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [adafruit](../../navigation/functional_block/power_supply/mosfet/adafruit/README.md) / [adaf_0e03b6](../../navigation/functional_block/power_supply/mosfet/adafruit/adaf_0e03b6/README.md) | Q2 AON7401 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Matrix host row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_922455](../../navigation/functional_block/connector/header/adafruit/adaf_922455/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B3 · Matrix host row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_922455_b3](../../navigation/functional_block/connector/header/adafruit/adaf_922455_b3/README.md) | [JP4 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B4 · Matrix row 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0e03b6_b4](../../navigation/functional_block/connector/header/adafruit/adaf_0e03b6_b4/README.md) | [JP2 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B5 · Matrix row 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0e03b6_b5](../../navigation/functional_block/connector/header/adafruit/adaf_0e03b6_b5/README.md) | [JP3 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B6 · Matrix output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0e03b6_b6](../../navigation/functional_block/connector/header/adafruit/adaf_0e03b6_b6/README.md) | JP15 Shrouded 2x8 (unmatched) |
| [B7 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_922455](../../navigation/functional_block/connector/header/feather/adafruit/adaf_922455/README.md) | MS1 FEATHERWING (unmatched) |
| [B8 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_922455](../../navigation/functional_block/connector/power/adafruit/adaf_922455/README.md) | X1 2.1mm (unmatched) |
| [B9 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_922455](../../navigation/functional_block/connector/terminal/adafruit/adaf_922455/README.md) | X2 5.08mm (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=922455&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/programming/reset/adafruit/adaf_a3a917/README.md) | SW1 KMR2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

GPIO12 drives CLK. A5 and A4 drive G1 and G2. RX and TX become LAT and OE. E contacts remain separate.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Matrix host row | ADDR_A to D, R1, B2 and CLK share MS1. SCL and SDA pass through. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B3) | Matrix host row | R2, B1, G2 and G1 plus LAT and OE reach JP15. SPI passes through. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | Matrix row 1 | OE, CLK, A and C addresses and red and blue data share JP15. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Matrix row 2 | Green data, LAT, B and D addresses, ground and separate E contacts share JP15. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B6) | Matrix output | JP2 and JP3 repeat RGB data, CLK, OE, LAT, addresses and separate E contacts. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B7) | Feather host | RGB and address lines run to JP15. RX and TX carry LAT and OE. SPI and I²C pass through. |
<!-- catalogue-blocks:end -->
