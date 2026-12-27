# Adafruit AirLift Shield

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

OOMP matched **29 of 38 eligible references (76.3%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C7 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14 | 10 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R7, R8 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | RGB PLCC | RGBLED_3535_PLCC6 | Component family was inferred, but package size was not. |
| ECC1 | ATECC108 | SOIC8 | No supported OOMP component family could be inferred. |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC4 | AP2112-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| M1 | ARDUINO_R3_ICSP_NODIM | ARDUINOR3_ICSP_NODIM | No supported OOMP component family could be inferred. |
| SW2 | Tactile | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U2 | 74HC4050 | SOIC16 | No supported OOMP component family could be inferred. |
| X1 | microSd | MICROSD | No supported OOMP component family could be inferred. |
| X2 | ESP32_WROOM32 | WROOM32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Airlift-Shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [wifi](../../navigation/board_pattern/shield/wifi/README.md) / [adafruit](../../navigation/board_pattern/shield/wifi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Air Lift Shield modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Logic](#logic-blocks) | [Memory](#memory-blocks) | [Security](#security-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_c14ced/README.md) | [R4 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_7705ad](../../navigation/functional_block/configuration/strap/adafruit/adaf_7705ad/README.md) | SJ7 D11_MOSI (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_7705ad_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_7705ad_b9/README.md) | SJ5 D12_MISO (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_7705ad_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_7705ad_b10/README.md) | SJ6 D13_SCLK (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_7705ad_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_7705ad_b11/README.md) | SJ2 ICSP_MISO (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_7705ad_b12](../../navigation/functional_block/configuration/strap/adafruit/adaf_7705ad_b12/README.md) | SJ4 ICSP_MOSI (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_7705ad_b13](../../navigation/functional_block/configuration/strap/adafruit/adaf_7705ad_b13/README.md) | SJ3 ISCP_SCLK (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced/README.md) | G0_JMP0 SOLDERJUMPER (unmatched) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced_b17](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced_b17/README.md) | RX_JMP0 SOLDERJUMPER (unmatched) |
| [B18 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced_b18](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced_b18/README.md) | TX_JMP0 SOLDERJUMPER (unmatched) |
| [B19 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced_b19](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced_b19/README.md) | CS_JMP0 SOLDERJUMPERCLOSED (unmatched) |
| [B20 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced_b20](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced_b20/README.md) | IRQ_JMP0 SOLDERJUMPERCLOSED (unmatched) |
| [B21 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced_b21](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced_b21/README.md) | RST_JMP0 SOLDERJUMPERCLOSED (unmatched) |
| [B22 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c14ced_b22](../../navigation/functional_block/configuration/strap/adafruit/adaf_c14ced_b22/README.md) | SD_JMP0 SOLDERJUMPERCLOSED (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_d163ec](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_d163ec/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Radio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [adafruit](../../navigation/functional_block/communication/radio/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/communication/radio/adafruit/adaf_c14ced/README.md) | X2 ESP32_WROOM32 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_c14ced/README.md) | IC4 AP2112-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B43 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B44 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B45 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B46 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_27a5af](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_27a5af/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_c14ced/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/analog/resistor/adafruit/adaf_c14ced/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_c14ced_b6](../../navigation/functional_block/analog/resistor/adafruit/adaf_c14ced_b6/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_c14ced_b7](../../navigation/functional_block/analog/resistor/adafruit/adaf_c14ced_b7/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/analog/transistor/adafruit/adaf_c14ced/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Digital and bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069/README.md) | [JP5 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B24 · Module control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced/README.md) | [JP1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B25 · Signal contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7705ad_b20](../../navigation/functional_block/connector/header/adafruit/adaf_7705ad_b20/README.md) | [JP10 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B26 · Signal contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7705ad_b21](../../navigation/functional_block/connector/header/adafruit/adaf_7705ad_b21/README.md) | [JP11 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B27 · Module control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b27](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b27/README.md) | [JP12 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B28 · Signal contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b28](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b28/README.md) | [JP13 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B29 · Signal contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b29](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b29/README.md) | [JP14 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B30 · Module control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b30](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b30/README.md) | [JP6 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B31 · Module control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b31](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b31/README.md) | [JP7 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B32 · Module control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd32da](../../navigation/functional_block/connector/header/adafruit/adaf_bd32da/README.md) | [JP8 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B33 · Signal contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7705ad_b24](../../navigation/functional_block/connector/header/adafruit/adaf_7705ad_b24/README.md) | [JP9 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B34 · Analog fanout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7705ad_b25](../../navigation/functional_block/connector/header/adafruit/adaf_7705ad_b25/README.md) | [JP4 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B35 · GPIO access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b35](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b35/README.md) | [JP2 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B36 · Host power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c14ced_b36](../../navigation/functional_block/connector/header/adafruit/adaf_c14ced_b36/README.md) | [JP3 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B37 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/header/arduino/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/connector/header/arduino/adafruit/adaf_c14ced/README.md) | M1 ARDUINO_R3_ICSP_NODIM (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/indicator/status/adafruit/adaf_c14ced/README.md) | D1 RGB PLCC (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/input/switch/adafruit/adaf_c14ced/README.md) | SW2 Tactile (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/adaf_c14ced/README.md) | U2 74HC4050 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/logic/buffer/adafruit/adaf_c14ced/README.md) | IC1 74AHC1G125 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_c14ced](../../navigation/functional_block/memory/removable/adafruit/adaf_c14ced/README.md) | X1 microSd (unmatched) |

### Security blocks

| Circuit and taxonomy | Components |
|---|---|
| [B48 · Authentication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [adafruit](../../navigation/functional_block/security/authentication/adafruit/README.md) / [adaf_c2218f](../../navigation/functional_block/security/authentication/adafruit/adaf_c2218f/README.md) | ECC1 ATECC108 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 buffers the return path. ECC1 is a separate authentication part. Verify ICSP links and separate SD and radio selects. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

48 blocks · 235 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B23) | Digital and bus | D8 to D13, SDA, SCL and AREF reach M1. Verify ICSP links separately. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B24) | Module control | ESP32_CS to U2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B25) | Signal contact | SCK to U2. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B26) | Signal contact | MOSI to U2. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B27) | Module control | SDCS to U2. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B28) | Signal contact | ESP_RX to U2. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B29) | Signal contact | ESP_TX to TX_JMP0. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B30) | Module control | ESP32_BUSY to IRQ_JMP0. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B31) | Module control | ESP32_RESET to U2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B32) | Module control | GPIO0 to G0_JMP0. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B33) | Signal contact | MISO to IC1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B34) | Analog fanout | A0 through A5 parallel M1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B35) | GPIO access | D0 to D7 parallel M1. Check individual links before use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B36) | Host power | VIN, +5V, +3V, VIOREF and reset parallel M1. NC connects to RESERVED. |
| [M1](oomp_normalized/presentation/functional_blocks.html#B37) | Arduino host | ICSP MISO, MOSI and SCK require link checks. SDA and SCL also reach JP5. Verify separate selects. |
<!-- catalogue-blocks:end -->
