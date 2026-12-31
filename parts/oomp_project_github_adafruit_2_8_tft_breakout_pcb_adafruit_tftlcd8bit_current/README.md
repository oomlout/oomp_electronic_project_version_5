# Adafruit_tftlcd8bit

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 17 eligible references (64.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 24 footprints. The last render placed 11 component models. Check model coverage for IC3, IC2, UNK2X10BREAKOUT0, Q1, IC1, CN1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_47_ohm`](https://oom.lt/electronic_resistor_0805_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| UNK1X20BREAKOUT0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | ILI9325_28TFT | ILI9325_28INCH_TS | Component family was inferred, but package size was not. |
| IC1 | LP298XS | SOT23-5L | No supported OOMP component family could be inferred. |
| IC2 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| Q1 | 2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| UNK2X10BREAKOUT0 | PINHD-2X10 | 2X10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **184 DRC violations** (6 errors and 178 warnings) and **12 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/2.8-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0009](../board_pattern_display_tft/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit tftlcd8bit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0091/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0093/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0121/README.md) |

[Backlight](#circuit-1) | [Panel](#circuit-2) | [Linear regulator](#circuit-3) | [Buffer](#circuit-4) | [Power and data header](#circuit-5) | [Power and data header](#circuit-6) | [VCC rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Backlight · Q1 · 2222

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0007](../functional_block_drive_backlight/example/example_0007/README.md) | Q1 2222 (unmatched) · [R1 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R2 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R3 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R4 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Panel · CN1 · ILI9325_28TFT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Panel · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [ili9325](../../navigation/functional_block/display/panel/ili9325/README.md) / [example_0001](../functional_block_display_panel_ili9325/example/example_0001/README.md) | CN1 ILI9325_28TFT (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-3"></a>
### Linear regulator · IC1 · LP298XS

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lp298](../../navigation/functional_block/power_supply/linear_regulator/lp298/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_lp298/example/example_0001/README.md)<br>↳ Input bypass · C5 2.2uF+ · +5V to GND<br>↳ Output bypass · C3 0.1uF · VCC to GND | IC1 LP298XS (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C5 2.2uF+](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |

<a name="circuit-4"></a>
### Buffer · 2 × 74ACT245DW

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Buffer · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74act245](../../navigation/functional_block/communication/buffer/74act245/README.md) / [example_0001](../functional_block_communication_buffer_74act245/example/example_0001/README.md) | IC2 74ACT245DW (unmatched) |
| [B5 · Buffer · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74act245](../../navigation/functional_block/communication/buffer/74act245/README.md) / [example_0002](../functional_block_communication_buffer_74act245/example/example_0002/README.md) | IC3 74ACT245DW (unmatched) |

<a name="circuit-5"></a>
### Power and data header · UNK1X20BREAKOUT0 · 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · UNK1X20BREAKOUT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0192](../functional_block_connector_header/example/example_0192/README.md)<br>UNK1X20BREAKOUT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [UNK1X20BREAKOUT0 PINHD-1X20](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-6"></a>
### Power and data header · UNK2X10BREAKOUT0 · 2 × 10 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · UNK2X10BREAKOUT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0193](../functional_block_connector_header/example/example_0193/README.md)<br>UNK2X10BREAKOUT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | UNK2X10BREAKOUT0 PINHD-2X10 (unmatched) |

<a name="circuit-7"></a>
### VCC rail bypass · 0.1uF · 2.2uF+

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0797](../functional_block_power_supply_bypass/example/example_0797/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B9 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0162](../functional_block_power_supply_bypass/example/example_0162/README.md) | [C1 2.2uF+](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Both breakout rows expose the eight data lines via IC2. IC3 buffers commands. Panel touch contacts bypass both buffers. Check 74ACT245DW supply and fitted variant. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 145 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [UNK1X20BREAKOUT0](oomp_normalized/presentation/functional_blocks.html#B6) | Parallel TFT and touch | LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1. |
| [UNK2X10BREAKOUT0](oomp_normalized/presentation/functional_blocks.html#B7) | Parallel TFT and touch | LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1. |
<!-- catalogue-blocks:end -->
