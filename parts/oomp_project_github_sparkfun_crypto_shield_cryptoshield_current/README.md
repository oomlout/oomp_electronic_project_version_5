# Hardware/cryptoshield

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

OOMP matched **27 of 39 eligible references (69.2%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C7, C10, C11, C12 | 8 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C8, C9 | 4 | [`electronic_capacitor_0603_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2, Q3 | 3 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5, R6, R7 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STAT0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 3V | BATTCON_12MM | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| S2 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | 74LVC1G04 | SOT353 | No supported OOMP component family could be inferred. |
| U2 | 33mhz | CRYSTAL-OSC-SMD-5X3.2 | No supported OOMP component family could be inferred. |
| U3 | ID-12/20SMD | ID-12_SMD | No supported OOMP component family could be inferred. |
| U4 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| U5 | ATAES132 | SOIC8 | No supported OOMP component family could be inferred. |
| U6 | AT97SC3204T | TSSOP28 | No supported OOMP component family could be inferred. |
| U7 | DS3231M | SOIC8 | No supported OOMP component family could be inferred. |
| U8 | ATSHA204_SOIC8 | SOIC8 | No supported OOMP component family could be inferred. |
| U9 | ATECC108 | SOIC8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/CryptoShield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [security_shield](../../navigation/board_pattern/security_shield/README.md) / [i2c](../../navigation/board_pattern/security_shield/i2c/README.md) / [sparkfun](../../navigation/board_pattern/security_shield/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="cryptoshield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Level translation](#level-translation-blocks) | [Clock](#clock-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Security](#security-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/indicator/activity/sparkfun/spar_7a87b0/README.md) | [STAT0 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_7a87b0/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_7a87b0_b3](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_7a87b0_b3/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · DS3231M](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds3231](../../navigation/functional_block/clock/realtime/ds3231/README.md) / [sparkfun](../../navigation/functional_block/clock/realtime/ds3231/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/clock/realtime/ds3231/sparkfun/spar_7a87b0/README.md) | U7 DS3231M (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Oscillator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [sparkfun](../../navigation/functional_block/clock/oscillator/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/clock/oscillator/sparkfun/spar_7a87b0/README.md) | U2 33mhz (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/analog/capacitor/sparkfun/spar_7a87b0/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_7a87b0_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_7a87b0_b6/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_7a87b0/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_7a87b0_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_7a87b0_b8/README.md) | [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B9 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/analog/resistor/sparkfun/spar_7a87b0/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_7a87b0_b10](../../navigation/functional_block/analog/resistor/sparkfun/spar_7a87b0_b10/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/analog/transistor/sparkfun/spar_7a87b0/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_7a87b0/README.md) | BAT1 3V (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rfid](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [sparkfun](../../navigation/functional_block/communication/rfid/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/communication/rfid/sparkfun/spar_7a87b0/README.md) | U3 ID-12/20SMD (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/configuration/strap/sparkfun/spar_7a87b0/README.md) | A4 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7a87b0_b16](../../navigation/functional_block/configuration/strap/sparkfun/spar_7a87b0_b16/README.md) | A5 JUMPER-PAD-2-NOYES_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/connector/arduino/sparkfun/spar_7a87b0/README.md) | U4 ARDUINO_R3_SHIELD (unmatched) |
| [B18 · RTC backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/connector/header/sparkfun/spar_7a87b0/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B19 · Clock and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7a87b0_b19](../../navigation/functional_block/connector/header/sparkfun/spar_7a87b0_b19/README.md) | [JP2 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B20 · Bus and antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7a87b0_b20](../../navigation/functional_block/connector/header/sparkfun/spar_7a87b0_b20/README.md) | [JP3 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Inverter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [sparkfun](../../navigation/functional_block/logic/inverter/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/logic/inverter/sparkfun/spar_7a87b0/README.md) | U1 74LVC1G04 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Ataes132](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [ataes132](../../navigation/functional_block/memory/eeprom/ataes132/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/ataes132/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/memory/eeprom/ataes132/sparkfun/spar_7a87b0/README.md) | U5 ATAES132 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0/README.md) | [C10 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0/README.md) | [C11 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0/README.md) | [C4 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C5 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C6 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B31 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C8 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C9 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/programming/debug_port/sparkfun/spar_7a87b0/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |
| [B34 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/programming/reset/sparkfun/spar_7a87b0/README.md) | S2 Reset (unmatched) |

### Security blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Atecc108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [atecc108](../../navigation/functional_block/security/authentication/atecc108/README.md) / [sparkfun](../../navigation/functional_block/security/authentication/atecc108/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/security/authentication/atecc108/sparkfun/spar_7a87b0/README.md) | U9 ATECC108 (unmatched) |
| [B36 · Atsha204](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [atsha204](../../navigation/functional_block/security/authentication/atsha204/README.md) / [sparkfun](../../navigation/functional_block/security/authentication/atsha204/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/security/authentication/atsha204/sparkfun/spar_7a87b0/README.md) | U8 ATSHA204_SOIC8 (unmatched) |
| [B37 · At97sc3204t](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [tpm](../../navigation/functional_block/security/tpm/README.md) / [at97sc3204t](../../navigation/functional_block/security/tpm/at97sc3204t/README.md) / [sparkfun](../../navigation/functional_block/security/tpm/at97sc3204t/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/security/tpm/at97sc3204t/sparkfun/spar_7a87b0/README.md) | U6 AT97SC3204T (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 is a powered oscillator driving TPM_CLK. PP reaches S2. ANT1 and ANT2 reach U3. Verify installed device variants.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 186 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U4](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino security interface | SCL_IN and SDA_IN share the rows with reset, RX and VCCIO. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | RTC backup | VBAT reaches the clock backup branch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | Clock and status | 32KHZ and SQW reach the RTC. PP also reaches S2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Bus and antenna | SCL/SDA share the row with ANT1 and ANT2 from U3. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B33) | Unassigned debug lands | The debug footprint has no assigned nets in the available CAD. |
<!-- catalogue-blocks:end -->
