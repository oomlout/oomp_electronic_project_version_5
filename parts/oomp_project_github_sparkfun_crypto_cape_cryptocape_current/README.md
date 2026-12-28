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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [security](../../navigation/board_pattern/shield/security/README.md) / [example_0001](../board_pattern_shield_security/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="cryptocape modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0386/README.md) · [SPI](../interface_digital_spi/example/example_0170/README.md) · [In-system programming](../interface_programming_isp/example/example_0014/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0014/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0178/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0296/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0332/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0344/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0131/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Activity](#circuit-2) | [Realtime](#circuit-3) | [Microcontroller](#circuit-4) | [Rail bias](#circuit-5) | [Backup](#circuit-6) | [Crystal](#circuit-7) | [Strap](#circuit-8) | [Data only header](#circuit-9) | [I²C header](#circuit-10) | [UART header](#circuit-11) | [GPIO header](#circuit-12) | [Power and data header](#circuit-13) | [ISP header](#circuit-14) | [Eeprom](#circuit-15) | [3.3V rail bypass](#circuit-16) | [Authentication](#circuit-17) | [Tpm](#circuit-18)

<a name="circuit-1"></a>
### Pullups · I²C · R10 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0193](../functional_block_communication_i2c_pullups/example/example_0193/README.md) | [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R11 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 Pull Up Res Jmp (unmatched) |

<a name="circuit-2"></a>
### Activity · D1 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0597](../functional_block_indicator_activity/example/example_0597/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Realtime · RTC1 · DS3231M

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Realtime · RTC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds3231](../../navigation/functional_block/clock/realtime/ds3231/README.md) / [example_0005](../functional_block_clock_realtime_ds3231/example/example_0005/README.md) | RTC1 DS3231M (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Microcontroller · U2 · ATMEGA328P

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0021](../functional_block_controller_microcontroller_atmega328/example/example_0021/README.md)<br>↳ Local bypass · C10 0.1uF · 3.3V to GND (inferred, 2.06 mm)<br>↳ Local bypass · C14 0.1uF · 3.3V to GND | U2 ATMEGA328P (unmatched) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B31 · Local bypass for U2 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · 3 × 4.7k · 2 × 10k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1299](../functional_block_analog_rail_bias/example/example_1299/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1301](../functional_block_analog_rail_bias/example/example_1301/README.md) | [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1302](../functional_block_analog_rail_bias/example/example_1302/README.md) | [R6 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1303](../functional_block_analog_rail_bias/example/example_1303/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B9 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1304](../functional_block_analog_rail_bias/example/example_1304/README.md) | [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B10 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1300](../functional_block_analog_rail_bias/example/example_1300/README.md) | [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-6"></a>
### Backup · BAT1 · 3V

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Backup · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0014](../functional_block_battery_backup/example/example_0014/README.md) | BAT1 3V (unmatched) |

<a name="circuit-7"></a>
### Crystal · 33mhz · 8MHZ

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0114](../functional_block_clock_crystal/example/example_0114/README.md)<br>↳ Local bypass · C13 2200pf · 3.3V to GND (inferred, 3.36 mm)<br>↳ Local bypass · C2 .1uf · 3.3V to GND (inferred, 2.18 mm)<br>↳ Local bypass · C5 .1uf · 3.3V to GND (inferred, 2.43 mm) | U1 33mhz (unmatched) |
| [B36 · Local bypass for U1 (inferred) · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C13 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B28 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1166](../functional_block_power_supply_bypass/example/example_1166/README.md) | [C2 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Local bypass for U1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1166](../functional_block_power_supply_bypass/example/example_1166/README.md) | [C5 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Crystal · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0115](../functional_block_clock_crystal/example/example_0115/README.md) | Y2 8MHZ (unmatched) |

<a name="circuit-8"></a>
### Strap · Clears A0 · Clears A1

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0679](../functional_block_configuration_strap/example/example_0679/README.md) | JP1 Clears A0 (unmatched) |
| [B15 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0680](../functional_block_configuration_strap/example/example_0680/README.md) | JP2 Clears A1 (unmatched) |

<a name="circuit-9"></a>
### Data only header · 4 × 2 pads · 2.54 mm · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Data only header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1943](../functional_block_connector_header/example/example_1943/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP14 JUMPER-2PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B17 · Data only header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1944](../functional_block_connector_header/example/example_1944/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP13 Jump for Read/Write](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B20 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1947](../functional_block_connector_header/example/example_1947/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP6 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B22 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1949](../functional_block_connector_header/example/example_1949/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 Serial Program JMP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B23 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1950](../functional_block_connector_header/example/example_1950/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 Serial Program JMP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### I²C header · JP7 · 2 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · I²C header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1945](../functional_block_connector_header/example/example_1945/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP7 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-11"></a>
### UART header · JP8 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · UART header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1946](../functional_block_connector_header/example/example_1946/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP8 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### GPIO header · JP5 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1948](../functional_block_connector_header/example/example_1948/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-13"></a>
### Power and data header · U$2 · 92 pads

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Power and data header · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [beaglebone](../../navigation/functional_block/connector/header/beaglebone/README.md) / [example_0001](../functional_block_connector_header_beaglebone/example/example_0001/README.md)<br>U$2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | U$2 BEAGLE_BONE_BLACK_CAPE (unmatched) |

<a name="circuit-14"></a>
### ISP header · J1 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · ISP header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0008](../functional_block_connector_header_isp/example/example_0008/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-15"></a>
### Eeprom · U3 · EEPROM-I2CSMD

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Eeprom · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0010](../functional_block_memory_eeprom/example/example_0010/README.md)<br>↳ Local bypass · C1 0.1u · 3.3V to GND (inferred, 2.03 mm) | U3 EEPROM-I2CSMD (unmatched) |
| [B30 · Local bypass for U3 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1105](../functional_block_power_supply_bypass/example/example_1105/README.md) | [C1 0.1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-16"></a>
### 3.3V rail bypass · 3 × 0.1uF · 3 × 2200pf + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · 3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1166](../functional_block_power_supply_bypass/example/example_1166/README.md) | [C11 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B32 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B33 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B34 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B35 · 3.3V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C12 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B37 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C7 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B38 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C8 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |

<a name="circuit-17"></a>
### Authentication · ATAES132 · ATECC108 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Authentication · AES1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [example_0005](../functional_block_security_authentication/example/example_0005/README.md) | AES1 ATAES132 (unmatched) |
| [B40 · Authentication · ECC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [example_0006](../functional_block_security_authentication/example/example_0006/README.md) | ECC1 ATECC108 (unmatched) |
| [B41 · Authentication · SHA1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [example_0007](../functional_block_security_authentication/example/example_0007/README.md) | SHA1 ATSHA204 (unmatched) |

<a name="circuit-18"></a>
### Tpm · TPM1 · AT97SC3204T

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Tpm · TPM1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [tpm](../../navigation/functional_block/security/tpm/README.md) / [example_0001](../functional_block_security_tpm/example/example_0001/README.md) | TPM1 AT97SC3204T (unmatched) |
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
