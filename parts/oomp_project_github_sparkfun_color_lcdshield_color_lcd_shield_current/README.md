# hardware/Color-LCD-Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **17 of 26 eligible references (65.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 32 footprints. The last render placed 15 component models. Check model coverage for U$1, DIGITAL_0_7, L1, U1, D1, S4, S1, R4, C3, DIGITAL_8_13, S3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ANALOG0, POWER0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C1 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| R1, R5, R7, R9, R11 | 5 | [`electronic_resistor_0402_3300_ohm`](https://oom.lt/electronic_resistor_0402_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_15000_ohm`](https://oom.lt/electronic_resistor_0402_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_180_ohm`](https://oom.lt/electronic_resistor_0402_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0402_0_27_ohm`](https://oom.lt/electronic_resistor_0402_0_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R6, R8, R10, R12 | 4 | [`electronic_resistor_0402_1800_ohm`](https://oom.lt/electronic_resistor_0402_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | EIA7343 | Component family was inferred, but package size was not. |
| DIGITAL_0_7 | M08 | 1X08 | Component family was inferred, but package size was not. |
| DIGITAL_8_13 | M08 | 1X08 | Component family was inferred, but package size was not. |
| L1 | 220uH | NPI75C | Component family was inferred, but package size was not. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S3 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S4 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MC34063SMD | SO08 | No supported OOMP component family could be inferred. |
| U$1 | NOKIA6100_LCD | NOKIA6100_LCD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ColorLCDShield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [lcd](../../navigation/board_pattern/display/lcd/README.md) / [example_0002](../board_pattern_display_lcd/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Color LCD Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0118/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

[Switching converter](#circuit-1) | [Divider](#circuit-2) | [Panel](#circuit-3) | [Strap](#circuit-4) | [Data only header](#circuit-5) | [Power header](#circuit-6) | [GPIO header](#circuit-7) | [SPI header](#circuit-8) | [Switch](#circuit-9)

<a name="circuit-1"></a>
### Switching converter · U1 · MC34063SMD

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [mc34063](../../navigation/functional_block/power_supply/switching_converter/boost/mc34063/README.md) / [example_0001](../functional_block_power_supply_switching_converter_boost_mc34063/example/example_0001/README.md) | U1 MC34063SMD (unmatched) · L1 220uH (unmatched) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [R1 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) · [R2 15k](https://oom.lt/electronic_resistor_0402_15000_ohm) · [R3 180](https://oom.lt/electronic_resistor_0402_180_ohm) · [R4 .27](https://oom.lt/electronic_resistor_0402_0_27_ohm) · [C1 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) · [C2 .1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · C3 100uF (unmatched) |

<a name="circuit-2"></a>
### Divider · 4 × 1.8k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Divider · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [example_0003](../functional_block_level_translation_divider/example/example_0003/README.md) | [R6 1.8k](https://oom.lt/electronic_resistor_0402_1800_ohm) · [R5 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) |
| [B3 · Divider · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [example_0004](../functional_block_level_translation_divider/example/example_0004/README.md) | [R8 1.8k](https://oom.lt/electronic_resistor_0402_1800_ohm) · [R7 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) |
| [B4 · Divider · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [example_0005](../functional_block_level_translation_divider/example/example_0005/README.md) | [R10 1.8k](https://oom.lt/electronic_resistor_0402_1800_ohm) · [R9 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) |
| [B5 · Divider · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [example_0006](../functional_block_level_translation_divider/example/example_0006/README.md) | [R12 1.8k](https://oom.lt/electronic_resistor_0402_1800_ohm) · [R11 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) |

<a name="circuit-3"></a>
### Panel · U$1 · NOKIA6100_LCD

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Panel · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0053](../functional_block_display_panel/example/example_0053/README.md) | U$1 NOKIA6100_LCD (unmatched) |

<a name="circuit-4"></a>
### Strap · 3 × SOLDERJUMPERTRACE

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0541](../functional_block_configuration_strap/example/example_0541/README.md) | SJ1 SOLDERJUMPERTRACE (unmatched) |
| [B8 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0542](../functional_block_configuration_strap/example/example_0542/README.md) | SJ2 SOLDERJUMPERTRACE (unmatched) |
| [B9 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0543](../functional_block_configuration_strap/example/example_0543/README.md) | SJ3 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-5"></a>
### Data only header · ANALOG0 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · ANALOG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1572](../functional_block_connector_header/example/example_1572/README.md)<br>ANALOG0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [ANALOG0 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-6"></a>
### Power header · POWER0 · 6 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · POWER0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1573](../functional_block_connector_header/example/example_1573/README.md)<br>POWER0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [POWER0 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### GPIO header · DIGITAL_0_7 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · DIGITAL_0_7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1574](../functional_block_connector_header/example/example_1574/README.md)<br>DIGITAL_0_7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | DIGITAL_0_7 M08 (unmatched) |

<a name="circuit-8"></a>
### SPI header · DIGITAL_8_13 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · SPI header · DIGITAL_8_13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1575](../functional_block_connector_header/example/example_1575/README.md)<br>DIGITAL_8_13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | DIGITAL_8_13 M08 (unmatched) |

<a name="circuit-9"></a>
### Switch · 3 × TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0484](../functional_block_input_switch/example/example_0484/README.md) | S1 TAC_SWITCHSMD (unmatched) |
| [B15 · Switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0485](../functional_block_input_switch/example/example_0485/README.md) | S3 TAC_SWITCHSMD (unmatched) |
| [B16 · Switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252661&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0486](../functional_block_input_switch/example/example_0486/README.md) | S4 TAC_SWITCHSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary Eagle. Converted D8, D9, D11 and D13 reach four separate LCD dividers. Three switch jumpers route to D3 through D5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 97 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ANALOG0](oomp_normalized/presentation/functional_blocks.html#B10) | Analog row | A0 through A5 have no other terminal in this export. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B11) | Shield supply | 3.3V feeds the panel. 5V feeds the VLED converter. VIN and RESET have no peer. |
| [DIGITAL_0_7](oomp_normalized/presentation/functional_blocks.html#B12) | Switch row | D3, D4 and D5 can reach S4, S3 and S1 through SJ2, SJ1 and SJ3 respectively. |
| [DIGITAL_8_13](oomp_normalized/presentation/functional_blocks.html#B13) | Panel bus | D8, D9, D11 and D13 feed reset, select, data and clock dividers. |
<!-- catalogue-blocks:end -->
