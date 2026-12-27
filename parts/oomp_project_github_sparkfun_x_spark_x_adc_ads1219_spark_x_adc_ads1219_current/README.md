# Hardware/SparkX_ADC_ADS1219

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

OOMP matched **19 of 21 eligible references (90.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 83 other references. The PCB contains 81 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw`](https://oom.lt/electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Qwiic_RA | SparkFun-Connector:JST04_1MM_RA | No supported OOMP component family could be inferred. |
| J2 | Qwiic_RA | SparkFun-Connector:JST04_1MM_RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfunX/SparkX_ADC_ADS1219)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_x_spark_x_adc_ads1219_spark_x_adc_ads1219_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog_converter](../../navigation/board_pattern/analog_converter/README.md) / [i2c](../../navigation/board_pattern/analog_converter/i2c/README.md) / [sparkfun_x](../../navigation/board_pattern/analog_converter/i2c/sparkfun_x/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Qwiic 24 Bit ADC - 4 Channel (ADS1219) modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power LED](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun_x](../../navigation/functional_block/indicator/status/power/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/indicator/status/power/sparkfun_x/spar_6b40b5/README.md) | [D1 Red](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP2 ~ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun_x](../../navigation/functional_block/connector/i2c/qwiic/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/connector/i2c/qwiic/sparkfun_x/spar_6b40b5/README.md) | J1 Qwiic_RA (unmatched) · J2 Qwiic_RA (unmatched) · [J6 I2C_01x04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B17 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_214b07](../../navigation/functional_block/connector/header/sparkfun/spar_214b07/README.md) | [J5 Conn_01x02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · ADC and reference](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_214b07_b18](../../navigation/functional_block/connector/header/sparkfun/spar_214b07_b18/README.md) | [J3 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B19 · Analog supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_214b07_b19](../../navigation/functional_block/connector/header/sparkfun/spar_214b07_b19/README.md) | [J4 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun_x](../../navigation/functional_block/communication/i2c/pullups/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/communication/i2c/pullups/sparkfun_x/spar_6b40b5/README.md) | [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP3 ~ (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun_x](../../navigation/functional_block/analog/capacitor/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/analog/capacitor/sparkfun_x/spar_6b40b5/README.md) | [C4 0.1uF_0603_25V_20%](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_214b07_b5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_214b07_b5/README.md) | [C3 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B6 · Ads1219](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1219](../../navigation/functional_block/analog/converter/ads1219/README.md) / [sparkfun_x](../../navigation/functional_block/analog/converter/ads1219/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/analog/converter/ads1219/sparkfun_x/spar_6b40b5/README.md) | [U1 ADS1219IPW](https://oom.lt/electronic_ic_converter_analog_to_digital_converter_tssop_16_texas_instruments_ads1219ipw) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun_x](../../navigation/functional_block/analog/rail_bias/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/analog/rail_bias/sparkfun_x/spar_6b40b5/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/strap/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/configuration/strap/sparkfun_x/spar_6b40b5/README.md) | JP1 ~ (unmatched) |
| [B9 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5/README.md) | JP10 ~ (unmatched) |
| [B10 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b10](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b10/README.md) | JP11 ~ (unmatched) |
| [B11 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b11](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b11/README.md) | JP4 ~ (unmatched) |
| [B12 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b12](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b12/README.md) | JP5 ~ (unmatched) |
| [B13 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b13](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b13/README.md) | JP6 ~ (unmatched) |
| [B14 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b14](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b14/README.md) | JP7 ~ (unmatched) |
| [B15 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b15](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b15/README.md) | JP8 ~ (unmatched) |
| [B16 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/address/sparkfun_x/README.md) / [spar_6b40b5_b16](../../navigation/functional_block/configuration/address/sparkfun_x/spar_6b40b5_b16/README.md) | JP9 ~ (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun_x](../../navigation/functional_block/power_supply/bypass/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/power_supply/bypass/sparkfun_x/spar_6b40b5/README.md) | [C2 0.1uF_0603_25V_20%](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun_x](../../navigation/functional_block/power_supply/bypass/sparkfun_x/README.md) / [spar_6b40b5_b21](../../navigation/functional_block/power_supply/bypass/sparkfun_x/spar_6b40b5_b21/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b40b5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun_x](../../navigation/functional_block/programming/reset_bias/sparkfun_x/README.md) / [spar_6b40b5](../../navigation/functional_block/programming/reset_bias/sparkfun_x/spar_6b40b5/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4–7 and JP8–11 offer ground, supply, SDA or SCL for A0 and A1. JP1 links VDDA. Check the supply and address links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 89 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access | SCL/SDA reach U1, both Qwiic sockets and address options. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B17) | Control contacts | DRDY and RESET reach U1 with separate pull-ups. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B18) | ADC and reference | AIN0–3 and REFP/N reach U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B19) | Analog supply | VDDA and ground reach the analog bypass branch. Check JP1. |
<!-- catalogue-blocks:end -->
