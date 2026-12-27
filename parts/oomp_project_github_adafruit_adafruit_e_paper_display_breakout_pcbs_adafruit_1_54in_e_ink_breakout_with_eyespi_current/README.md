# Adafruit 1.54in eInk Breakout with EYESPI

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 37 eligible references (70.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 71 other references. The PCB contains 70 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C7, C8, C16, C22, C23, C24 | 11 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C15, C20, C21 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R5, R6 | 5 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$4, U$5, U$6 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D3 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| EINK1 | EINK_24PIN_154IN | EINK_154IN | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| R4 | 0.47ohm | 0805_10MGAP | The exact normalized component is not present in the OOMP parts directory. |
| U1 | 74LVC245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U4 | 23K640-I/SN | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| X1 | EYE_SPI_DISPLAY_FLIP | EYE_SPI_DISPLAY_BOTCONTACT | No supported OOMP component family could be inferred. |
| X2 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **116 DRC violations** (11 errors and 105 warnings) and **49 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-E-Paper-Display-Breakout-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [spi](../../navigation/board_pattern/display_breakout/spi/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 1.54in e Ink Breakout with EYESPI modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · E-paper bias pins](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [eink](../../navigation/functional_block/display/eink/README.md) / [adafruit](../../navigation/functional_block/display/eink/adafruit/README.md) / [adaf_4b0ba4](../../navigation/functional_block/display/eink/adafruit/adaf_4b0ba4/README.md) | EINK1 EINK_24PIN_154IN (unmatched) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Gate rail converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [adafruit](../../navigation/functional_block/power_supply/display_bias/adafruit/README.md) / [adaf_4b0ba4](../../navigation/functional_block/power_supply/display_bias/adafruit/adaf_4b0ba4/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D3 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 4.7uF/25V](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) · [R4 0.47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) (candidate) |
| [B3 · AP2127K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/README.md) / [adaf_4b0ba4](../../navigation/functional_block/power_supply/linear_regulator/ap2127/adafruit/adaf_4b0ba4/README.md) | [U2 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C20 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C21 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e5aa26](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e5aa26/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_27a5af](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_27a5af/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_27a5af](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_27a5af/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_27a5af](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_27a5af/README.md) | [C8 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Enable pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pullup](../../navigation/functional_block/configuration/enable_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/enable_pullup/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/configuration/enable_pullup/adafruit/adaf_0ab7f0/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B5 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/pullup/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/configuration/pullup/adafruit/adaf_0ab7f0/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B6 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/pullup/adafruit/README.md) / [adaf_0ab7f0_b6](../../navigation/functional_block/configuration/pullup/adafruit/adaf_0ab7f0_b6/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B7 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/pullup/adafruit/README.md) / [adaf_0ab7f0_b7](../../navigation/functional_block/configuration/pullup/adafruit/adaf_0ab7f0_b7/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Eyespi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [eyespi](../../navigation/functional_block/connector/fpc/eyespi/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/eyespi/adafruit/README.md) / [adaf_4b0ba4](../../navigation/functional_block/connector/fpc/eyespi/adafruit/adaf_4b0ba4/README.md) | X1 EYE_SPI_DISPLAY_FLIP (unmatched) |
| [B9 · E-paper and SRAM SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/connector/header/adafruit/adaf_0ab7f0/README.md) | [JP2 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 74lvc245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/README.md) / [adaf_4b0ba4](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/adaf_4b0ba4/README.md) | U1 74LVC245 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_4b0ba4](../../navigation/functional_block/memory/removable/adafruit/adaf_4b0ba4/README.md) | X2 MICROSD (unmatched) |
| [B12 · Spi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [sram](../../navigation/functional_block/memory/sram/README.md) / [spi](../../navigation/functional_block/memory/sram/spi/README.md) / [adafruit](../../navigation/functional_block/memory/sram/spi/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/memory/sram/spi/adafruit/adaf_0ab7f0/README.md) | U4 23K640-I/SN (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b0ba4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_0ab7f0/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

EINK1 drives Q5 via GDR. L1 is marked 10uH. RESE returns through R4. U4 is marked 23K640-I/SN. Verify fitted panel and logic variant. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 156 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | E-paper and SRAM SPI | MOSI and SCLK share a buffer. DISPCS, SRAMCS and SDCS select targets. BUSY and MISO return directly. ENABLE reaches U2. |
<!-- catalogue-blocks:end -->
