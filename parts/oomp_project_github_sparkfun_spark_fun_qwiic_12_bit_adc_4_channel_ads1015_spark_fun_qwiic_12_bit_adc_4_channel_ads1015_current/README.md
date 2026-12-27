# Hardware/SparkFun_Qwiic_12_Bit_ADC_-_4_Channel_ADS1015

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

OOMP matched **10 of 14 eligible references (71.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 79 other references. The PCB contains 73 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J3 | CONN_05X2NO_SILK | 2X5_NOSILK | Component family was inferred, but package size was not. |
| J4 | Screw Pin | SCREWTERMINAL-3.5MM-6 | Component family was inferred, but package size was not. |
| U1 | ADS1015 | MSOP10 | No supported OOMP component family could be inferred. |
| VR1 | 10k | TRIMPOT-SMD-3MM-CLOSED | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_12_Bit_ADC_-_4_Channel_ADS1015)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_12_bit_adc_4_channel_ads1015_spark_fun_qwiic_12_bit_adc_4_channel_ads1015_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog_converter](../../navigation/board_pattern/analog_converter/README.md) / [sparkfun](../../navigation/board_pattern/analog_converter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Qwiic 12 Bit ADC 4 Channel ADS1015 modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_edd1bf/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · J3 CONN_05X2NO_SILK (unmatched) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/connector/header/sparkfun/spar_edd1bf/README.md) | J4 Screw Pin (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_edd1bf/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/indicator/status/power/sparkfun/spar_edd1bf/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Ads1015](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1015](../../navigation/functional_block/analog/converter/ads1015/README.md) / [sparkfun](../../navigation/functional_block/analog/converter/ads1015/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/analog/converter/ads1015/sparkfun/spar_edd1bf/README.md) | U1 ADS1015 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_edd1bf/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/configuration/strap/sparkfun/spar_edd1bf/README.md) | JP4 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B7 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/configuration/address/sparkfun/spar_edd1bf/README.md) | JP2 JUMPER-SMT_3_1-NC_TRACE_NO-SILK (unmatched) |
| [B8 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_edd1bf_b8](../../navigation/functional_block/configuration/address/sparkfun/spar_edd1bf_b8/README.md) | JP3 JUMPER-SMT_3_NO_NO_SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Trimmer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [trimmer](../../navigation/functional_block/input/trimmer/README.md) / [sparkfun](../../navigation/functional_block/input/trimmer/sparkfun/README.md) / [spar_edd1bf](../../navigation/functional_block/input/trimmer/sparkfun/spar_edd1bf/README.md) | VR1 10k (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=edd1bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_88112e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_88112e/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
