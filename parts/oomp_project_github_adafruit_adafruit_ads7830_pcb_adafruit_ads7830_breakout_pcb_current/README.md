# Adafruit ADS7830 Breakout PCB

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

OOMP matched **15 of 17 eligible references (88.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U$1, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ADC_ADS7830 | TSSOP16 | No supported OOMP component family could be inferred. |
| R2 | 5ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-ADS7830-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [adc](../../navigation/board_pattern/analog/adc/README.md) / [adafruit](../../navigation/board_pattern/analog/adc/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit ADS7830 Breakout PCB modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Eight-input ADC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads7830](../../navigation/functional_block/analog/converter/ads7830/README.md) / [adafruit](../../navigation/functional_block/analog/converter/ads7830/adafruit/README.md) / [adaf_0ad2ba](../../navigation/functional_block/analog/converter/ads7830/adafruit/adaf_0ad2ba/README.md) | IC1 ADC_ADS7830 (unmatched) · [R2 5ohm](https://oom.lt/electronic_resistor_0603_5_ohm) (candidate) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_0ad2ba](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_0ad2ba/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP3 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · ADC channels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0ad2ba](../../navigation/functional_block/connector/header/adafruit/adaf_0ad2ba/README.md) | [JP2 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_0ad2ba](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_0ad2ba/README.md) | [R3 10K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B5 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_0ad2ba](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_0ad2ba/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B6 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_0ad2ba_b6](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_0ad2ba_b6/README.md) | SJ4 SOLDERJUMPERCLOSED (unmatched) |
| [B7 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_0ad2ba](../../navigation/functional_block/configuration/address/adafruit/adaf_0ad2ba/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B8 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_d42faa](../../navigation/functional_block/configuration/address/adafruit/adaf_d42faa/README.md) | SJ3 SOLDERJUMPER (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_da5691](../../navigation/functional_block/indicator/status/power/adafruit/adaf_da5691/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ5 SOLDERJUMPERCLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A0 through A7 are analog channels. ADDR0 and ADDR1 are straps. Check SJ1 and SJ4 before driving REF or COM.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 76 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | ADC and bias | SCL and SDA reach IC1. REF, COM and both address lines are exposed. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | ADC channels | Pins 1 to 8 go directly to ADC channels A0 to A7. |
<!-- catalogue-blocks:end -->
