# MI0283QT_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **18 of 27 eligible references (66.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C7, C8, C9 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_47_ohm`](https://oom.lt/electronic_resistor_0603_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 2uF | C0805 | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 2uF | C0805 | The exact normalized component is not present in the OOMP parts directory. |
| CON1 | FE08-2 | FE08-2 | No supported OOMP component family could be inferred. |
| CON2 | FE08-1 | FE08 | No supported OOMP component family could be inferred. |
| IC1 | ADS7846 | SSOP16 | No supported OOMP component family could be inferred. |
| IC2 | 74LVC244 | SO20W | No supported OOMP component family could be inferred. |
| LCD0 | MI0283QT | MI0283QT | No supported OOMP component family could be inferred. |
| Q1 | N-CHN | MICRO3 | Component family was inferred, but package size was not. |
| U1 | TS5204-3V3 | SOT23 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/MI0283QT-Adapter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0045](../board_pattern_display_tft/example/example_0045/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="MI0283QT_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0943/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0838/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0376/README.md) |

[MI0283QT panel](#circuit-1) | [ADS7846 touch](#circuit-2) | [74LVC244 bus buffer](#circuit-3) | [Host connections](#circuit-4) | [TS5204 supply](#circuit-5) | [PWM backlight](#circuit-6)

<a name="circuit-1"></a>
### MI0283QT panel · LCD0 · MI0283QT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MI0283QT panel · LCD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [tft](../../navigation/functional_block/display/tft/README.md) / [example_0002](../functional_block_display_tft/example/example_0002/README.md) | LCD0 MI0283QT (unmatched) · ID(0)0 SJ2W (unmatched) · [C3 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### ADS7846 touch · IC1 · ADS7846

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ADS7846 touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [touch](../../navigation/functional_block/interface/touch/README.md) / [example_0002](../functional_block_interface_touch/example/example_0002/README.md)<br>↳ Local bypass · C5 100nF · +3V3 to GND | IC1 ADS7846 (unmatched) · [C9 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · UNK3V3-VREF0 SJ (unmatched) · [C5 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### 74LVC244 bus buffer · IC2 · 74LVC244

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 74LVC244 bus buffer · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [buffer](../../navigation/functional_block/interface/buffer/README.md) / [example_0001](../functional_block_interface_buffer/example/example_0001/README.md)<br>↳ Local bypass · C6 100nF · +3V3 to GND<br>↳ Local bypass · C7 100nF · +3V3 to GND | IC2 74LVC244 (unmatched) · [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R8 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R10 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C6 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Host connections · CON1 · 2 × 8 · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Host connections · CON1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0058](../functional_block_connector_header_power_data/example/example_0058/README.md)<br>CON1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | CON1 FE08-2 (unmatched) · CON2 FE08-1 (unmatched) · [C8 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### TS5204 supply · U1 · TS5204-3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · TS5204 supply · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0003/README.md) | U1 TS5204-3V3 (unmatched) · VCC-3V3 SJ (unmatched) · C1 2uF (unmatched) · C2 2uF (unmatched) |

<a name="circuit-6"></a>
### PWM backlight · Q1 · N-CHN

| Circuit and taxonomy | Components |
|---|---|
| [B6 · PWM backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [driver](../../navigation/functional_block/driver/README.md) / [led](../../navigation/functional_block/driver/led/README.md) / [example_0003](../functional_block_driver_led/example/example_0003/README.md) | Q1 N-CHN (unmatched) · [R1 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R2 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R3 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R4 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R5 47](https://oom.lt/electronic_resistor_0603_47_ohm) |

### Circuit diagrams

[MI0283QT panel](oomp_normalized/presentation/modules/B1.svg) · [ADS7846 touch](oomp_normalized/presentation/modules/B2.svg) · [74LVC244 bus buffer](oomp_normalized/presentation/modules/B3.svg) · [Host connections](oomp_normalized/presentation/modules/B4.svg) · [TS5204 supply](oomp_normalized/presentation/modules/B5.svg) · [PWM backlight](oomp_normalized/presentation/modules/B6.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg)

[Source at 7ec56e877d](https://github.com/watterott/MI0283QT-Adapter/tree/7ec56e877d2026f4794e4b59a13d5fb55460c599) · [Source manifest](../../config/part_details/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 18 placements, 0 missing models and 0 placements to review. 9 footprints remain unmatched.

Original design from [watterott/MI0283QT-Adapter](https://github.com/watterott/MI0283QT-Adapter). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An MI0283QT panel and ADS7846 touch controller share a buffered serial bus.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 160 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the LCD interface strap, supply bypass jumper and ADS reference before selecting host voltages.
<!-- catalogue-blocks:end -->
