# tfttouchshield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_2_8_inch_tft_shield_pcb_2_8_inch_tft_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_2_8_inch_tft_shield_pcb_2_8_inch_tft_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **10 of 18 eligible references (55.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 25 footprints. The last render placed 10 component models. Check model coverage for IC5, IC3, U$3, IC4, Q1, IC1, U$2, CN2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN2 | ILI9325_28TFT | ILI9325_28INCH_TS | Component family was inferred, but package size was not. |
| IC1 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| IC4 | ADP122 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC5 | AXP083-SAG | SOT23 | No supported OOMP component family could be inferred. |
| Q1 | 2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| U$2 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |
| U$3 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **142 DRC violations** (8 errors and 134 warnings) and **20 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_2.8_Inch_TFT_Shield_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_inch_tft_shield_pcb_2_8_inch_tft_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0026](../board_pattern_display_tft/example/example_0026/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="2.8 Inch TFT Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0335/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0357/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0466/README.md) |

[Backlight](#circuit-1) | [Panel](#circuit-2) | [Linear regulator](#circuit-3) | [Strap](#circuit-4) | [Arduino shield](#circuit-5) | [Bus transceiver](#circuit-6) | [Removable](#circuit-7) | [VCC rail bypass](#circuit-8) | [Reset](#circuit-9)

<a name="circuit-1"></a>
### Backlight · Q1 · 2222

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0020](../functional_block_drive_backlight/example/example_0020/README.md) | Q1 2222 (unmatched) · [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R3 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R4 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Panel · CN2 · ILI9325_28TFT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Panel · CN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [tft](../../navigation/functional_block/display/panel/tft/README.md) / [example_0004](../functional_block_display_panel_tft/example/example_0004/README.md) | CN2 ILI9325_28TFT (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · IC4 · ADP122

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0012](../functional_block_power_supply_linear_regulator/example/example_0012/README.md)<br>↳ Input bypass · C5 10uF · +5V to GND<br>↳ Output bypass · C2 0.1uF · VCC to GND | IC4 ADP122 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Strap · 3 × SJ

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · PIN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0215](../functional_block_configuration_strap/example/example_0215/README.md) | PIN3 SJ (unmatched) |
| [B5 · Strap · RD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0216](../functional_block_configuration_strap/example/example_0216/README.md) | RD0 SJ (unmatched) |
| [B6 · Strap · VCC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0217](../functional_block_configuration_strap/example/example_0217/README.md) | VCC0 SJ (unmatched) |

<a name="circuit-5"></a>
### Arduino shield · U$2 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Arduino shield · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0017](../functional_block_connector_arduino/example/example_0017/README.md)<br>U$2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$2 ARDUINO-NOHOLE (unmatched) |

<a name="circuit-6"></a>
### Bus transceiver · 2 × 74ACT245DW

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bus transceiver · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0003](../functional_block_logic_bus_transceiver/example/example_0003/README.md) | IC1 74ACT245DW (unmatched) |
| [B9 · Bus transceiver · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0004](../functional_block_logic_bus_transceiver/example/example_0004/README.md) | IC3 74ACT245DW (unmatched) |

<a name="circuit-7"></a>
### Removable · U$3 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Removable · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0034](../functional_block_memory_removable/example/example_0034/README.md) | U$3 MICROSD (unmatched) |

<a name="circuit-8"></a>
### VCC rail bypass · 2 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0797](../functional_block_power_supply_bypass/example/example_0797/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0797](../functional_block_power_supply_bypass/example/example_0797/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B13 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0540](../functional_block_power_supply_bypass/example/example_0540/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-9"></a>
### Reset · IC5 · AXP083-SAG

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0053](../functional_block_programming_reset/example/example_0053/README.md) | IC5 AXP083-SAG (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC4 reads ADP122 against the library name. IC1 carries eight LCD data lines. The card shares LCD_DATA4 and LCD_DATA6. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 154 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino display and card I/O | Eight LCD data lines share the rows with control pins. Card signals reuse LCD_DATA4 and LCD_DATA6. |
<!-- catalogue-blocks:end -->
