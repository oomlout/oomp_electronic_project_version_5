# Hardware/cryptocape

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

OOMP matched **32 of 44 eligible references (72.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 63 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C9, C10, C11, C14 | 10 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8, C12, C13 | 4 | [`electronic_capacitor_0603_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP7, JP8, JP13, JP14 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11 | 6 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AES1 | ATAES132 | SOIC8 | No supported OOMP component family could be inferred. |
| BAT1 | 3V | BATTCON_12MM | No supported OOMP component family could be inferred. |
| ECC1 | ATECC108 | SOIC8 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| RTC1 | DS3231M | SOIC8 | PCB pad count or mounting type conflicts with the inferred part. |
| SHA1 | ATSHA204 | SOIC8 | No supported OOMP component family could be inferred. |
| TPM1 | AT97SC3204T | TSSOP28 | No supported OOMP component family could be inferred. |
| U1 | 33mhz | CRYSTAL-OSC-SMD-5X3.2 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | EEPROM-I2CSMD | SO08 | No supported OOMP component family could be inferred. |
| U$2 | BEAGLE_BONE_BLACK_CAPE | BEAGLE_BONE_BLACK_CAPE | No supported OOMP component family could be inferred. |
| Y2 | 8MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/CryptoCape)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_crypto_cape_cryptocape_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [security](../../navigation/board_pattern/shield/security/README.md) / [sparkfun](../../navigation/board_pattern/shield/security/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="cryptocape modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Clock](#clock-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Security](#security-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_5ced6c/README.md) | [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R11 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 Pull Up Res Jmp (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_6b5ee6_b2](../../navigation/functional_block/indicator/activity/sparkfun/spar_6b5ee6_b2/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · DS3231M](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds3231](../../navigation/functional_block/clock/realtime/ds3231/README.md) / [sparkfun](../../navigation/functional_block/clock/realtime/ds3231/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/clock/realtime/ds3231/sparkfun/spar_5ced6c/README.md) | RTC1 DS3231M (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/clock/crystal/sparkfun/spar_5ced6c/README.md) | U1 33mhz (unmatched) |
| [B13 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_5ced6c_b13](../../navigation/functional_block/clock/crystal/sparkfun/spar_5ced6c_b13/README.md) | Y2 8MHZ (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_5ced6c/README.md) | U2 ATMEGA328P (unmatched) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5ced6c/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5ced6c_b6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5ced6c_b6/README.md) | [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5ced6c_b7](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5ced6c_b7/README.md) | [R6 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5ced6c_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5ced6c_b8/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5ced6c_b9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5ced6c_b9/README.md) | [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5ced6c_b10](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5ced6c_b10/README.md) | [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [sparkfun](../../navigation/functional_block/battery/backup/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/battery/backup/sparkfun/spar_5ced6c/README.md) | BAT1 3V (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/configuration/strap/sparkfun/spar_5ced6c/README.md) | JP1 Clears A0 (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_5ced6c_b15](../../navigation/functional_block/configuration/strap/sparkfun/spar_5ced6c_b15/README.md) | JP2 Clears A1 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · RTC outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c/README.md) | [JP14 JUMPER-2PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B17 · Write protect](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b17](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b17/README.md) | [JP13 Jump for Read/Write](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · I2C2 access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b18](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b18/README.md) | [JP7 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B19 · Host serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b19](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b19/README.md) | [JP8 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B20 · Analog access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b20](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b20/README.md) | [JP6 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B21 · GPIO access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b21](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b21/README.md) | [JP5 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B22 · UART links](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b22](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b22/README.md) | [JP3 Serial Program JMP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B23 · UART links](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5ced6c_b23](../../navigation/functional_block/connector/header/sparkfun/spar_5ced6c_b23/README.md) | [JP4 Serial Program JMP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · Beaglebone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [beaglebone](../../navigation/functional_block/connector/header/beaglebone/README.md) / [sparkfun](../../navigation/functional_block/connector/header/beaglebone/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/connector/header/beaglebone/sparkfun/spar_5ced6c/README.md) | U$2 BEAGLE_BONE_BLACK_CAPE (unmatched) |
| [B25 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [sparkfun](../../navigation/functional_block/connector/header/isp/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/connector/header/isp/sparkfun/spar_5ced6c/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/memory/eeprom/sparkfun/spar_5ced6c/README.md) | U3 EEPROM-I2CSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0/README.md) | [C11 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0/README.md) | [C2 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0/README.md) | [C5 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_5ced6c/README.md) | [C1 0.1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B31 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C12 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C13 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C7 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B38 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7a87b0_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7a87b0_b29/README.md) | [C8 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |

### Security blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Authentication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [sparkfun](../../navigation/functional_block/security/authentication/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/security/authentication/sparkfun/spar_5ced6c/README.md) | AES1 ATAES132 (unmatched) |
| [B40 · Authentication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [sparkfun](../../navigation/functional_block/security/authentication/sparkfun/README.md) / [spar_5ced6c_b40](../../navigation/functional_block/security/authentication/sparkfun/spar_5ced6c_b40/README.md) | ECC1 ATECC108 (unmatched) |
| [B41 · Authentication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [sparkfun](../../navigation/functional_block/security/authentication/sparkfun/README.md) / [spar_5ced6c_b41](../../navigation/functional_block/security/authentication/sparkfun/spar_5ced6c_b41/README.md) | SHA1 ATSHA204 (unmatched) |
| [B42 · Tpm](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [tpm](../../navigation/functional_block/security/tpm/README.md) / [sparkfun](../../navigation/functional_block/security/tpm/sparkfun/README.md) / [spar_5ced6c](../../navigation/functional_block/security/tpm/sparkfun/spar_5ced6c/README.md) | TPM1 AT97SC3204T (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The cape shares I2C2 with RTC1 and U2. JP3 and JP4 can join separate serial nets. Verify reset and write protect links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

42 blocks · 289 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP14](oomp_normalized/presentation/functional_blocks.html#B16) | RTC outputs | RTC1 provides 32KHZ and SQW contacts. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B17) | Write protect | A shunt can ground the U3 write protect pin. Check fitted state. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | I2C2 access | I2C2_SCL to AES1. I2C2_SDA to AES1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | Host serial | D0 and D1 reach the host. Check both JP3 and JP4 before expecting a UART connection through to U2. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B20) | Analog access | A0 to U2. A1 to U2. A2 to U2. A3 to U2. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | GPIO access | D2 to D10 connect to U2 alongside 3.3V and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B22) | UART links | One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B23) | UART links | One data line per shunt. D0 and D1 are separate from the primed U2 nets unless linked. |
| [U$2](oomp_normalized/presentation/functional_blocks.html#B24) | BeagleBone cape | I2C2_SCL and I2C2_SDA reach RTC1. D0 and D1 depend on JP3 and JP4 links to U2. Check SYS_RESET. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | MISO, MOSI, SCK and AT328P_RST go to U2. Verify target 3.3V and GND. |
<!-- catalogue-blocks:end -->
