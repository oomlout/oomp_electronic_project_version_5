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


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio_shield](../../navigation/board_pattern/radio_shield/README.md) / [spi](../../navigation/board_pattern/radio_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/radio_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Lo Ra Radio Bonnet with OLED modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · OLED and bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [adafruit](../../navigation/functional_block/display/panel/oled/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/display/panel/oled/adafruit/adaf_f00edd/README.md) | LCD1 OLED 128x32 (unmatched) · [R3 390K](https://oom.lt/electronic_resistor_0603_390000_ohm) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_f00edd/README.md) | [R5 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd/README.md) | CS0 SOLDERJUMPERCLOSED (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b6](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b6/README.md) | DIO0 SOLDERJUMPERCLOSED (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b7](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b7/README.md) | DIO1 SOLDERJUMPERCLOSED (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b8](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b8/README.md) | DIO2 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b9/README.md) | MISO0 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b10/README.md) | MOSI0 SOLDERJUMPERCLOSED (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b11/README.md) | RST0 SOLDERJUMPERCLOSED (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f00edd_b12](../../navigation/functional_block/configuration/strap/adafruit/adaf_f00edd_b12/README.md) | SCK0 SOLDERJUMPERCLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_f00edd/README.md) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_aee917](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_aee917/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Radio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [adafruit](../../navigation/functional_block/communication/radio/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/communication/radio/adafruit/adaf_f00edd/README.md) | U4 RFM69/9x (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [adafruit](../../navigation/functional_block/connector/antenna/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/connector/antenna/adafruit/adaf_f00edd/README.md) | X1 uFL/SMA (unmatched) |
| [B14 · Antenna feed](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd/README.md) | [JP6 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Pi buses and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b15](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b15/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B16 · Host rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b16](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b16/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B17 · Radio SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b17](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b17/README.md) | [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B18 · Radio DIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b18](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b18/README.md) | [JP3 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B19 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_f00edd/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/input/switch/adafruit/adaf_f00edd/README.md) | SW1 6mm (unmatched) |
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_f00edd_b21](../../navigation/functional_block/input/switch/adafruit/adaf_f00edd_b21/README.md) | SW2 6mm (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_f00edd_b22](../../navigation/functional_block/input/switch/adafruit/adaf_f00edd_b22/README.md) | SW3 6mm (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_f00edd](../../navigation/functional_block/programming/reset/adafruit/adaf_f00edd/README.md) | IC5 APX803 (unmatched) |
<!-- square:end -->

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
