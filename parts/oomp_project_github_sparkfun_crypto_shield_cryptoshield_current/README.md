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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [security_shield](../../navigation/board_pattern/security_shield/README.md) / [i2c](../../navigation/board_pattern/security_shield/i2c/README.md) / [example_0001](../board_pattern_security_shield_i2c/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="cryptoshield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0497/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0015/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0015/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0229/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0448/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Bus channel](#circuit-2) | [Realtime](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Transistor](#circuit-7) | [Coin cell](#circuit-8) | [Oscillator](#circuit-9) | [Rfid](#circuit-10) | [Strap](#circuit-11) | [Arduino shield](#circuit-12) | [Power header](#circuit-13) | [Data only header](#circuit-14) | [I²C header](#circuit-15) | [Inverter](#circuit-16) | [Eeprom](#circuit-17) | [3.3V rail bypass](#circuit-18) | [Debug port](#circuit-19) | [Reset](#circuit-20) | [Authentication](#circuit-21) | [Authentication](#circuit-22) | [Tpm](#circuit-23)

<a name="circuit-1"></a>
### Activity · STAT0 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · STAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0642](../functional_block_indicator_activity/example/example_0642/README.md) | [STAT0 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0091](../functional_block_level_translation_mosfet_bus_channel/example/example_0091/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus channel · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0092](../functional_block_level_translation_mosfet_bus_channel/example/example_0092/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Realtime · U7 · DS3231M

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Realtime · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds3231](../../navigation/functional_block/clock/realtime/ds3231/README.md) / [example_0006](../functional_block_clock_realtime_ds3231/example/example_0006/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND | U7 DS3231M (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Capacitor · 0.1uF · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1235](../functional_block_analog_capacitor/example/example_1235/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1236](../functional_block_analog_capacitor/example/example_1236/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) |

<a name="circuit-5"></a>
### Rail bias · 10K · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1459](../functional_block_analog_rail_bias/example/example_1459/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1460](../functional_block_analog_rail_bias/example/example_1460/README.md) | [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0870](../functional_block_analog_resistor/example/example_0870/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0871](../functional_block_analog_resistor/example/example_0871/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Transistor · Q1 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0249](../functional_block_analog_transistor/example/example_0249/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |

<a name="circuit-8"></a>
### Coin cell · BAT1 · 3V

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0028](../functional_block_battery_coin_cell/example/example_0028/README.md) | BAT1 3V (unmatched) |

<a name="circuit-9"></a>
### Oscillator · U2 · 33mhz

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Oscillator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [example_0008](../functional_block_clock_oscillator/example/example_0008/README.md)<br>↳ Local bypass · C10 .1uf · 3.3V to GND (inferred, 2.18 mm)<br>↳ Local bypass · C11 .1uf · 3.3V to GND (inferred, 2.43 mm) | U2 33mhz (unmatched) |
| [B23 · Local bypass for U2 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1166](../functional_block_power_supply_bypass/example/example_1166/README.md) | [C10 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B24 · Local bypass for U2 (inferred) · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1166](../functional_block_power_supply_bypass/example/example_1166/README.md) | [C11 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Rfid · U3 · ID-12/20SMD

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rfid · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [example_0001](../functional_block_communication_rfid/example/example_0001/README.md) | U3 ID-12/20SMD (unmatched) |

<a name="circuit-11"></a>
### Strap · 2 × JUMPER-PAD-2-NOYES_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Strap · A4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0759](../functional_block_configuration_strap/example/example_0759/README.md) | A4 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B16 · Strap · A5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0760](../functional_block_configuration_strap/example/example_0760/README.md) | A5 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-12"></a>
### Arduino shield · U4 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Arduino shield · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0044](../functional_block_connector_arduino/example/example_0044/README.md)<br>U4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U4 ARDUINO_R3_SHIELD (unmatched) |

<a name="circuit-13"></a>
### Power header · JP1 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2154](../functional_block_connector_header/example/example_2154/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-14"></a>
### Data only header · JP2 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2155](../functional_block_connector_header/example/example_2155/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-15"></a>
### I²C header · JP3 · 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · I²C header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2156](../functional_block_connector_header/example/example_2156/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP3 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-16"></a>
### Inverter · U1 · 74LVC1G04

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Inverter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [example_0009](../functional_block_logic_inverter/example/example_0009/README.md) | U1 74LVC1G04 (unmatched) |

<a name="circuit-17"></a>
### Eeprom · U5 · ATAES132

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Eeprom · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [ataes132](../../navigation/functional_block/memory/eeprom/ataes132/README.md) / [example_0001](../functional_block_memory_eeprom_ataes132/example/example_0001/README.md)<br>↳ Local bypass · C7 0.1uF · 3.3V to GND (inferred, 2.60 mm) | U5 ATAES132 (unmatched) |
| [B28 · Local bypass for U5 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-18"></a>
### 3.3V rail bypass · 2 × 2200pf

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C6 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B31 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C8 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |

<a name="circuit-19"></a>
### Debug port · J1 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Debug port · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0034](../functional_block_programming_debug_port/example/example_0034/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-20"></a>
### Reset · S2 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0161](../functional_block_programming_reset/example/example_0161/README.md) | S2 Reset (unmatched) |

<a name="circuit-21"></a>
### Authentication · U9 · ATECC108

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Authentication · U9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [atecc108](../../navigation/functional_block/security/authentication/atecc108/README.md) / [example_0001](../functional_block_security_authentication_atecc108/example/example_0001/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 2.60 mm) | U9 ATECC108 (unmatched) |
| [B26 · Local bypass for U9 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-22"></a>
### Authentication · U8 · ATSHA204_SOIC8

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Authentication · U8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [atsha204](../../navigation/functional_block/security/authentication/atsha204/README.md) / [example_0001](../functional_block_security_authentication_atsha204/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 2.60 mm) | U8 ATSHA204_SOIC8 (unmatched) |
| [B27 · Local bypass for U8 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-23"></a>
### Tpm · U6 · AT97SC3204T

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Tpm · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [tpm](../../navigation/functional_block/security/tpm/README.md) / [at97sc3204t](../../navigation/functional_block/security/tpm/at97sc3204t/README.md) / [example_0001](../functional_block_security_tpm_at97sc3204t/example/example_0001/README.md)<br>↳ Local bypass · C4 .1uf · 3.3V to GND (inferred, 2.23 mm)<br>↳ Local bypass · C5 2200pf · 3.3V to GND (inferred, 2.22 mm)<br>↳ Local bypass · C9 2200pf · 3.3V to GND (inferred, 2.55 mm) | U6 AT97SC3204T (unmatched) |
| [B25 · Local bypass for U6 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1166](../functional_block_power_supply_bypass/example/example_1166/README.md) | [C4 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Local bypass for U6 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C5 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
| [B32 · Local bypass for U6 (inferred) · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1167](../functional_block_power_supply_bypass/example/example_1167/README.md) | [C9 2200pf](https://oom.lt/electronic_capacitor_0603_2_2_nano_farad) |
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
