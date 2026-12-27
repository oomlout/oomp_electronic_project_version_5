# Hardware/GPS_Shield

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

OOMP matched **28 of 36 eligible references (77.8%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP4, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP14 | 11 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP13, JP21 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP15 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP16, JP17 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 12mm | BATTCON_12MM | No supported OOMP component family could be inferred. |
| J1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD_ICSP_NOLABELS | No supported OOMP component family could be inferred. |
| J2 | USD_CONNECTOR | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S2 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | APK2112-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | GP3906-TLP | GP3906-TLP | No supported OOMP component family could be inferred. |
| U3 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GPS_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gps_shield_gps_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gps_shield](../../navigation/board_pattern/gps_shield/README.md) / [uart](../../navigation/board_pattern/gps_shield/uart/README.md) / [sparkfun](../../navigation/board_pattern/gps_shield/uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="GPS Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/indicator/activity/sparkfun/spar_b7e900/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 330](https://oom.lt/electronic_resistor_0603_330_ohm) · SJ9 GPS-LED (unmatched) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/indicator/status/power/sparkfun/spar_b7e900/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ2 PWR-LED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · APK2112-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_b7e900/README.md) | U1 APK2112-3.3V (unmatched) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B40 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/analog/capacitor/sparkfun/spar_b7e900/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_b7e900/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_b7e900_b6](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_b7e900_b6/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900/README.md) | SJ6 CS (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b10](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b10/README.md) | SJ4 D_RX (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b11](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b11/README.md) | SJ5 D_TX (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b12/README.md) | SJ3 IOREF (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b13](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b13/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b14](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b14/README.md) | SJ11 VBAT-3.3V (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b15](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b15/README.md) | SJ8 uSD-MISO (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b16](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b16/README.md) | SJ10 uSD-MOSI (unmatched) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_b7e900_b17](../../navigation/functional_block/configuration/strap/sparkfun/spar_b7e900_b17/README.md) | SJ7 uSD-SCK (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_b7e900/README.md) | BAT1 12mm (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gps](../../navigation/functional_block/communication/gps/README.md) / [sparkfun](../../navigation/functional_block/communication/gps/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/communication/gps/sparkfun/spar_b7e900/README.md) | U2 GP3906-TLP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/connector/arduino/sparkfun/spar_b7e900/README.md) | J1 ARDUINO_R3_SHIELD (unmatched) |
| [B19 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900/README.md) | [JP16 M01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b20](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b20/README.md) | [JP17 M01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B21 · Switched serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b21](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b21/README.md) | [JP15 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B22 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b22](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b22/README.md) | [JP5 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B23 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b23](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b23/README.md) | [JP3 M07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B24 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b24](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b24/README.md) | [JP13 M08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B25 · GPS interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b25](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b25/README.md) | [JP21 M08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B26 · Selectable rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b26](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b26/README.md) | [JP1 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B27 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b27](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b27/README.md) | [JP10 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B28 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP11 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B29 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP12 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B30 · Host digital row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b7e900_b30](../../navigation/functional_block/connector/header/sparkfun/spar_b7e900_b30/README.md) | [JP14 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B31 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP2 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B32 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP4 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B33 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP6 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B34 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP7 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B35 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP8 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B36 · Unassigned lands](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4d15a5_b8](../../navigation/functional_block/connector/header/sparkfun/spar_4d15a5_b8/README.md) | [JP9 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/input/switch/sparkfun/spar_b7e900/README.md) | S2 DPDT (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_b7e900/README.md) | U3 TXB0108 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/memory/removable/sparkfun/spar_b7e900/README.md) | J2 USD_CONNECTOR (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_b7e900](../../navigation/functional_block/programming/reset/sparkfun/spar_b7e900/README.md) | S1 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S2 selects serial paths. SJ7/8/10 select SPI sources. Check SJ3 for IOREF and SJ11 for battery coupling.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

41 blocks · 285 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B18) | Arduino GPS serial | HW_RX and HW_TX share the rows with D8_SW_RX and D9_SW_TX for serial routing. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | CD reaches the card detect contact. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | HV_CS reaches SJ6 and U3. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B21) | Switched serial | The two S2 contacts run through SJ4/5 to D8_SW_RX and D9_SW_TX. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | IOREF, RESET, 5V and 3.3VIN reach J1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Serial access | HW_RX and HW_TX share host digital lines and reach S2. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B25) | GPS interface | GPS_RX/TX, FIX, reset and PPS reach U2. V_BATT reaches the backup branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Selectable rail | All ten contacts share the SJ1 selected rail. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Ground access | Shared contacts on GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B28) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B29) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B30) | Host digital row | D8/D9 are switched serial. D10–13 can feed SPI through the card links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B33) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B34) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B35) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B36) | Unassigned lands | No signal assigned to these contacts in the source. |
<!-- catalogue-blocks:end -->
