# Adafruit_1.5_128x128_RGB_OLED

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

OOMP matched **22 of 28 eligible references (78.6%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C7, C9 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_boost_converter_adjustable_sot_23_5_onsemi_fan5331sx`](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_23_5_onsemi_fan5331sx) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| U4 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$22, U$23, U$24, U$25 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | microSD | MICROSD | Component family was inferred, but package size was not. |
| D2 | BAT54T1G | SOD-123 | Component family was inferred, but package size was not. |
| L1 | 10uH | INDUCTOR_1007 | Component family was inferred, but package size was not. |
| R4 | 600K | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 50 | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | UG-2828GDEDF11 | FPC_XF2M-3015-1A | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-1.5inch-Color-OLED-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [oled](../../navigation/board_pattern/display/oled/README.md) / [example_0017](../board_pattern_display_oled/example/example_0017/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 1.5 128x128 RGB OLED modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0307/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0395/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0638/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0425/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0556/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Panel](#circuit-1) | [Mode](#circuit-2) | [Switching converter](#circuit-3) | [Linear regulator](#circuit-4) | [SPI header](#circuit-5) | [74hc4050](#circuit-6) | [Removable](#circuit-7) | [3.3V rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Panel · U1 · UG-2828GDEDF11

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0012](../functional_block_display_panel_oled/example/example_0012/README.md)<br>↳ Local bypass · C4 1.0uF · N$3 to GND | U1 UG-2828GDEDF11 (unmatched) · R4 600K (unmatched) · [C2 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · R5 50 (unmatched) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-2"></a>
### Mode · SJ1 · BS0

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Mode · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0028](../functional_block_configuration_mode/example/example_0028/README.md) | SJ1 BS0 (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Switching converter · U3 · FAN5331SX

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switching converter · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0006](../functional_block_power_supply_switching_converter_boost/example/example_0006/README.md)<br>↳ Input bypass · C7 10uF · 3.3V to GND (inferred, 2.84 mm) | [U3 FAN5331SX](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_23_5_onsemi_fan5331sx) · L1 10uH (unmatched) · D2 BAT54T1G (unmatched) · [C1 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R6 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B10 · Local bypass for U3 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0717](../functional_block_power_supply_bypass/example/example_0717/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U2 · MIC5225-3.3v

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0022](../functional_block_power_supply_linear_regulator_mic5225/example/example_0022/README.md)<br>↳ Input bypass · C6 10uF · VIN to GND<br>↳ Output bypass · C9 10uF · 3.3V to GND | [U2 MIC5225-3.3v](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### SPI header · JP1 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0892](../functional_block_connector_header/example/example_0892/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-6"></a>
### 74hc4050 · U4 · 74HC4050D

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 74hc4050 · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0027](../functional_block_level_translation_integrated_74hc4050/example/example_0027/README.md) | [U4 74HC4050D](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) |

<a name="circuit-7"></a>
### Removable · CN1 · microSD

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Removable · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0005](../functional_block_memory_removable/example/example_0005/README.md) | CN1 microSD (unmatched) |

<a name="circuit-8"></a>
### 3.3V rail bypass · 1.0uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0623](../functional_block_power_supply_bypass/example/example_0623/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B9 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0717](../functional_block_power_supply_bypass/example/example_0717/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 uses the same UG-2828GDEDF11 identifier across two marked panel resolutions. Verify fit. U3 boosts 3.3V to the named 13V rail. D1 and D3 belong to VSL. OCS and SCS are independent. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 115 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | OLED and SD card SPI | U4 gates 5 and 6 translate the clock and data pair. OCS, SCS, DC and RESET enter U4. SD_CD and SD_DOUT return from CN1. |
<!-- catalogue-blocks:end -->
