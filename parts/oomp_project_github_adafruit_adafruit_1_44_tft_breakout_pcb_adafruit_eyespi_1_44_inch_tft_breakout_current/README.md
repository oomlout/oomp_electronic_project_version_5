# Adafruit EYESPI 1.44 inch TFT Breakout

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

OOMP matched **14 of 18 eligible references (77.8%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| TFT2 | DISP_LCD_ST7735_1.44IN | TFT_1.44IN_128_128 | No supported OOMP component family could be inferred. |
| U2 | 74HC4050PWR | TSSOP16 | Check the package and manufacturer suffix. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| X2 | EYE_SPI_DISPLAY_FLIP | EYE_SPI_DISPLAY_BOTCONTACT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-1.44-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_eyespi_1_44_inch_tft_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0002](../board_pattern_display_tft/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit EYESPI 1.44 inch TFT Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0004/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0005/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0004/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0005/README.md) |

[Backlight](#circuit-1) | [Panel](#circuit-2) | [Linear regulator](#circuit-3) | [Pullup](#circuit-4) | [Eyespi](#circuit-5) | [SPI header](#circuit-6) | [74hc4050](#circuit-7) | [Removable](#circuit-8) | [+3V3 rail bypass](#circuit-9) | [Reset bias](#circuit-10)

<a name="circuit-1"></a>
### Backlight · Q3 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0001](../functional_block_drive_backlight/example/example_0001/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Panel · TFT2 · DISP_LCD_ST7735_1.44IN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Panel · TFT2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [st7735](../../navigation/functional_block/display/panel/st7735/README.md) / [example_0001](../functional_block_display_panel_st7735/example/example_0001/README.md) | TFT2 DISP_LCD_ST7735_1.44IN (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U1 · AP2127K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [example_0009](../functional_block_power_supply_linear_regulator_ap2127/example/example_0009/README.md)<br>↳ Input bypass · C1 10uF · VIN to GND<br>↳ Output bypass · C2 10uF · +3V3 to GND | [U1 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Pullup · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullup · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0020](../functional_block_configuration_pullup/example/example_0020/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Pullup · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0021](../functional_block_configuration_pullup/example/example_0021/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Eyespi · X2 · EYE_SPI_DISPLAY_FLIP

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Eyespi · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [eyespi](../../navigation/functional_block/connector/fpc/eyespi/README.md) / [example_0006](../functional_block_connector_fpc_eyespi/example/example_0006/README.md) | X2 EYE_SPI_DISPLAY_FLIP (unmatched) |

<a name="circuit-6"></a>
### SPI header · JP1 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0744](../functional_block_connector_header/example/example_0744/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-7"></a>
### 74hc4050 · U2 · 74HC4050PWR

| Circuit and taxonomy | Components |
|---|---|
| [B8 · 74hc4050 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0001](../functional_block_level_translation_integrated_74hc4050/example/example_0001/README.md) | [U2 74HC4050PWR](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_tssop_16_nexperia_74hc4050pw_118) (candidate) |

<a name="circuit-8"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0003](../functional_block_memory_removable/example/example_0003/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-9"></a>
### +3V3 rail bypass · C4 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · +3V3 rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0483](../functional_block_power_supply_bypass/example/example_0483/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Reset bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00b3fe&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0001](../functional_block_programming_reset_bias/example/example_0001/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2 and JP1 share the bus. U2 buffers commands, SPI clock and data to TFT2 and X1. Q3 connects panel cathode directly to its drain. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | TFT and SD card SPI | SCK and MOSI enter U2. TFTCS and CARDCS select devices. LITE drives Q3 and MISO returns from X1. |
<!-- catalogue-blocks:end -->
