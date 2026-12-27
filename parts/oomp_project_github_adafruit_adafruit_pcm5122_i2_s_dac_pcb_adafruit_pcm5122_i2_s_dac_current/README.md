# Adafruit PCM5122 I2S DAC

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

OOMP matched **27 of 29 eligible references (93.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 75 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C11, C12, C13, C19, C22 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0603_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C14, C16, C21 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R15 | 3 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R4, R6 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$11, U$12, U$13, U$14 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | PCM5122 | SSOP-28N | No supported OOMP component family could be inferred. |
| X3 | TRRS_2SWITCH_PJ332A | PJ-332A | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PCM5122-I2S-DAC-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [adafruit](../../navigation/board_pattern/audio/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit PCM5122 I2 S DAC modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Stereo DAC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [dac](../../navigation/functional_block/audio/dac/README.md) / [adafruit](../../navigation/functional_block/audio/dac/adafruit/README.md) / [adaf_416d50](../../navigation/functional_block/audio/dac/adafruit/adaf_416d50/README.md) | U1 PCM5122 (unmatched) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R8 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B2 · Stereo filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [adafruit](../../navigation/functional_block/audio/filter/adafruit/README.md) / [adaf_416d50](../../navigation/functional_block/audio/filter/adafruit/adaf_416d50/README.md) | [R4 470](https://oom.lt/electronic_resistor_0603_470_ohm) · [C7 2.2nF](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) · [R6 470](https://oom.lt/electronic_resistor_0603_470_ohm) · [C8 2.2nF](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_416d50](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_416d50/README.md) | [R1 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_416d50_b4](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_416d50_b4/README.md) | [R15 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B5 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_416d50_b5](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_416d50_b5/README.md) | [R3 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_416d50](../../navigation/functional_block/configuration/strap/adafruit/adaf_416d50/README.md) | SJ1 SOLDERJUMPER (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · AP2127K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/README.md) / [adaf_16b84b](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/adaf_16b84b/README.md) | [U2 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b13/README.md) | [C21 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae_b29](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae_b29/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae_b29](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae_b29/README.md) | [C22 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_16b84b](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_16b84b/README.md) | [FB1 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Trrs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [trrs](../../navigation/functional_block/connector/audio/trrs/README.md) / [adafruit](../../navigation/functional_block/connector/audio/trrs/adafruit/README.md) / [adaf_416d50](../../navigation/functional_block/connector/audio/trrs/adafruit/adaf_416d50/README.md) | X3 TRRS_2SWITCH_PJ332A (unmatched) |
| [B9 · DAC control and mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_416d50](../../navigation/functional_block/connector/header/adafruit/adaf_416d50/README.md) | [JP2 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B10 · I²S and stereo out](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_416d50_b10](../../navigation/functional_block/connector/header/adafruit/adaf_416d50_b10/README.md) | [JP3 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

DEMPH reaches VCOM with 10 uF and 100k to AGND. CPVDD uses 3.3V. SJ1 can link M/S high. FB1 feeds AVDD from 3.3V. Ferrite ratings unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 119 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | DAC control and mode | DEMPH reaches VCOM. SCL/SCK, SDA/MOSI, MODE2/CS and ADDR1/MISO/FMT share functions. Mode unknown. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | I²S and stereo out | WORDSEL_IN, DATA_IN and BITCLK_IN feed the DAC. OUTL/R share X3 after RC filtering. MCLK and MUTE direct. |
<!-- catalogue-blocks:end -->
