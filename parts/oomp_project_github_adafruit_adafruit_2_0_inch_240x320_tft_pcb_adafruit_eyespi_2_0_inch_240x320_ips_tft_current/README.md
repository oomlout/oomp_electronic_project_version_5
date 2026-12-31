# Adafruit EYESPI 2.0 Inch 240x320 IPS TFT

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_eyespi_2_0_inch_240x320_ips_tft_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_eyespi_2_0_inch_240x320_ips_tft_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 18 eligible references (77.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 48 footprints. The last render placed 11 component models. Check model coverage for X1, U3, X2, IC1, DISP1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0805_10_ohm`](https://oom.lt/electronic_resistor_0805_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5, R7, R8 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U$3, U$4 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| DISP1 | DISP_LCD_GENERIC_SPI_2.0IN_240X320 | TFT_2.0IN_240X320_12P | Component family was inferred, but package size was not. |
| IC1 | RESET_SUPERVISORAPX80X_SA | SOT23-WIDE | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| X2 | EYE_SPI_DISPLAY_FLIP | EYE_SPI_DISPLAY_BOTCONTACT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **42 DRC violations** (2 errors and 40 warnings) and **27 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-2.0-inch-240x320-TFT-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_0_inch_240x320_tft_pcb_adafruit_eyespi_2_0_inch_240x320_ips_tft_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0007](../board_pattern_display_tft/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit EYESPI 2.0 Inch 240x320 IPS TFT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0042/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0060/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0066/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0082/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0033/README.md) |

[Reset](#circuit-1) | [Backlight](#circuit-2) | [Panel](#circuit-3) | [Linear regulator](#circuit-4) | [Pullup](#circuit-5) | [Eyespi](#circuit-6) | [SPI header](#circuit-7) | [74hc4050](#circuit-8) | [Removable](#circuit-9) | [3.3V rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Reset · IC1 · RESET_SUPERVISORAPX80X_SA

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0009](../functional_block_programming_reset/example/example_0009/README.md) | IC1 RESET_SUPERVISORAPX80X_SA (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Backlight · Q1 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0005](../functional_block_drive_backlight/example/example_0005/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R1 10](https://oom.lt/electronic_resistor_0805_10_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Panel · DISP1 · DISP_LCD_GENERIC_SPI_2.0IN_240X320

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · DISP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0005](../functional_block_display_panel/example/example_0005/README.md) | DISP1 DISP_LCD_GENERIC_SPI_2.0IN_240X320 (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U2 · AP2127K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_ap2127/example/example_0002/README.md)<br>↳ Input bypass · C1 10uF · VIN to GND<br>↳ Output bypass · C2 10uF · 3.3V to GND | [U2 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Pullup · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullup · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0009](../functional_block_configuration_pullup/example/example_0009/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Pullup · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0008](../functional_block_configuration_pullup/example/example_0008/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-6"></a>
### Eyespi · X2 · EYE_SPI_DISPLAY_FLIP

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Eyespi · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [eyespi](../../navigation/functional_block/connector/fpc/eyespi/README.md) / [example_0001](../functional_block_connector_fpc_eyespi/example/example_0001/README.md) | X2 EYE_SPI_DISPLAY_FLIP (unmatched) |

<a name="circuit-7"></a>
### SPI header · JP1 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0128](../functional_block_connector_header/example/example_0128/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-8"></a>
### 74hc4050 · U3 · 74HC4050D

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 74hc4050 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0005](../functional_block_level_translation_integrated_74hc4050/example/example_0005/README.md) | [U3 74HC4050D](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) |

<a name="circuit-9"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0020](../functional_block_memory_removable/example/example_0020/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C3 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=179d29&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2 parallels the JP1 controls. U3 translates SCLK and MOSI. X1 returns MISO directly. Q1 sinks backlight current through R1. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | TFT and SD card SPI | SCLK_5V and MOSI_5V enter U3. SDCS_5V and TFTCS_5V select targets. MISO returns directly. BACKLIGHT controls Q1. |
<!-- catalogue-blocks:end -->
