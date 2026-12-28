# Adafruit NeoTrellis 4x4

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **33 of 60 eligible references (55.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 89 other references. The PCB contains 118 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C8 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, D16 | 16 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R6, R7, R8 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | ATSAMD09D14A-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| IC3 | 741G125DBVAHCT | SOT23-5 | No supported OOMP component family could be inferred. |
| JP1 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| JP2 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| JP3 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| JP4 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED3 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED4 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED5 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED6 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED7 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED8 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED9 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED10 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED11 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED12 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED13 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED14 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED15 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED16 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| TP1 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP2 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP3 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP4 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| X2 | STEMMA_I2C_RASMT | JSTPH4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **643 DRC violations** (260 errors and 383 warnings) and **70 unconnected items**. 28 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoTrellis-4x4-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [keypad](../../navigation/board_pattern/input/keypad/README.md) / [adafruit](../../navigation/board_pattern/input/keypad/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Neo Trellis 4x4 modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Lighting](#lighting-blocks) | [Logic](#logic-blocks) | [Test](#test-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Matrix D9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0001](../functional_block_input_switch_matrix/example/example_0001/README.md) | U$4 ELAST_10X10 (unmatched) · [D9 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B2 · Matrix D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0009](../functional_block_input_switch_matrix/example/example_0009/README.md) | U$5 ELAST_10X10 (unmatched) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B3 · Matrix D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0010](../functional_block_input_switch_matrix/example/example_0010/README.md) | U$6 ELAST_10X10 (unmatched) · [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B4 · Matrix D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0011](../functional_block_input_switch_matrix/example/example_0011/README.md) | U$7 ELAST_10X10 (unmatched) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B5 · Matrix D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0012](../functional_block_input_switch_matrix/example/example_0012/README.md) | U$8 ELAST_10X10 (unmatched) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B6 · Matrix D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0013](../functional_block_input_switch_matrix/example/example_0013/README.md) | U$9 ELAST_10X10 (unmatched) · [D5 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B7 · Matrix D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0014](../functional_block_input_switch_matrix/example/example_0014/README.md) | U$10 ELAST_10X10 (unmatched) · [D6 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B8 · Matrix D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0015](../functional_block_input_switch_matrix/example/example_0015/README.md) | U$11 ELAST_10X10 (unmatched) · [D7 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B9 · Matrix D8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0016](../functional_block_input_switch_matrix/example/example_0016/README.md) | U$12 ELAST_10X10 (unmatched) · [D8 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B10 · Matrix D10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0002](../functional_block_input_switch_matrix/example/example_0002/README.md) | U$23 ELAST_10X10 (unmatched) · [D10 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B11 · Matrix D12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0003](../functional_block_input_switch_matrix/example/example_0003/README.md) | U$24 ELAST_10X10 (unmatched) · [D12 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B12 · Matrix D11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0004](../functional_block_input_switch_matrix/example/example_0004/README.md) | U$25 ELAST_10X10 (unmatched) · [D11 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B13 · Matrix D13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0005](../functional_block_input_switch_matrix/example/example_0005/README.md) | U$26 ELAST_10X10 (unmatched) · [D13 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B14 · Matrix D14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0006](../functional_block_input_switch_matrix/example/example_0006/README.md) | U$27 ELAST_10X10 (unmatched) · [D14 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B15 · Matrix D15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0007](../functional_block_input_switch_matrix/example/example_0007/README.md) | U$28 ELAST_10X10 (unmatched) · [D15 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B16 · Matrix D16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0008](../functional_block_input_switch_matrix/example/example_0008/README.md) | U$29 ELAST_10X10 (unmatched) · [D16 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0043](../functional_block_level_translation_mosfet_bus_channel/example/example_0043/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0013](../functional_block_level_translation_mosfet_bus_channel/example/example_0013/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · ATSAMD09D14A-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09d14amu](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) / [example_0003](../functional_block_controller_microcontroller_atsamd09d14amu/example/example_0003/README.md) | IC2 ATSAMD09D14A-MU (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [example_0014](../functional_block_power_supply_linear_regulator_ap2112/example/example_0014/README.md) | [U2 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B53 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0315](../functional_block_power_supply_bypass/example/example_0315/README.md) | [C1 10u](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B54 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0315](../functional_block_power_supply_bypass/example/example_0315/README.md) | [C2 10u](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B55 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0315](../functional_block_power_supply_bypass/example/example_0315/README.md) | [C3 10u](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B56 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0315](../functional_block_power_supply_bypass/example/example_0315/README.md) | [C4 10u](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0211](../functional_block_analog_rail_bias/example/example_0211/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0212](../functional_block_analog_rail_bias/example/example_0212/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0127](../functional_block_analog_resistor/example/example_0127/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0128](../functional_block_analog_resistor/example/example_0128/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0039](../functional_block_configuration_address/example/example_0039/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B26 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0119](../functional_block_configuration_address/example/example_0119/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B27 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0031](../functional_block_configuration_address/example/example_0031/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B28 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0124](../functional_block_configuration_address/example/example_0124/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B29 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0123](../functional_block_configuration_address/example/example_0123/README.md) | SJ9 SOLDERJUMPER (unmatched) |
| [B30 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0103](../functional_block_configuration_strap/example/example_0103/README.md) | SJ4 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Keypad extension](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0375](../functional_block_connector_header/example/example_0375/README.md) | JP1 HEADER-1X5EDGESMT (unmatched) |
| [B32 · Keypad extension](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0375](../functional_block_connector_header/example/example_0375/README.md) | JP2 HEADER-1X5EDGESMT (unmatched) |
| [B33 · Keypad extension](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0375](../functional_block_connector_header/example/example_0375/README.md) | JP3 HEADER-1X5EDGESMT (unmatched) |
| [B34 · Keypad extension](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0375](../functional_block_connector_header/example/example_0375/README.md) | JP4 HEADER-1X5EDGESMT (unmatched) |
| [B35 · I2c](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [example_0011](../functional_block_connector_i2c/example/example_0011/README.md) | X2 STEMMA_I2C_RASMT (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0009](../functional_block_lighting_addressable_ws2812b/example/example_0009/README.md) | LED1 WS2812B3535 (unmatched) |
| [B37 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0010](../functional_block_lighting_addressable_ws2812b/example/example_0010/README.md) | LED10 WS2812B3535 (unmatched) |
| [B38 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0011](../functional_block_lighting_addressable_ws2812b/example/example_0011/README.md) | LED11 WS2812B3535 (unmatched) |
| [B39 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0012](../functional_block_lighting_addressable_ws2812b/example/example_0012/README.md) | LED12 WS2812B3535 (unmatched) |
| [B40 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0013](../functional_block_lighting_addressable_ws2812b/example/example_0013/README.md) | LED13 WS2812B3535 (unmatched) |
| [B41 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0014](../functional_block_lighting_addressable_ws2812b/example/example_0014/README.md) | LED14 WS2812B3535 (unmatched) |
| [B42 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0015](../functional_block_lighting_addressable_ws2812b/example/example_0015/README.md) | LED15 WS2812B3535 (unmatched) |
| [B43 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0016](../functional_block_lighting_addressable_ws2812b/example/example_0016/README.md) | LED16 WS2812B3535 (unmatched) |
| [B44 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0017](../functional_block_lighting_addressable_ws2812b/example/example_0017/README.md) | LED2 WS2812B3535 (unmatched) |
| [B45 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0018](../functional_block_lighting_addressable_ws2812b/example/example_0018/README.md) | LED3 WS2812B3535 (unmatched) |
| [B46 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0019](../functional_block_lighting_addressable_ws2812b/example/example_0019/README.md) | LED4 WS2812B3535 (unmatched) |
| [B47 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0020](../functional_block_lighting_addressable_ws2812b/example/example_0020/README.md) | LED5 WS2812B3535 (unmatched) |
| [B48 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0021](../functional_block_lighting_addressable_ws2812b/example/example_0021/README.md) | LED6 WS2812B3535 (unmatched) |
| [B49 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0022](../functional_block_lighting_addressable_ws2812b/example/example_0022/README.md) | LED7 WS2812B3535 (unmatched) |
| [B50 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0023](../functional_block_lighting_addressable_ws2812b/example/example_0023/README.md) | LED8 WS2812B3535 (unmatched) |
| [B51 · Ws2812b](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable](../../navigation/functional_block/lighting/addressable/README.md) / [ws2812b](../../navigation/functional_block/lighting/addressable/ws2812b/README.md) / [example_0024](../functional_block_lighting_addressable_ws2812b/example/example_0024/README.md) | LED9 WS2812B3535 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B52 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0005](../functional_block_logic_buffer/example/example_0005/README.md) | IC3 74AHCT1G125DBV (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B57 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP1 TESTPOINT (unmatched) |
| [B58 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP2 TESTPOINT (unmatched) |
| [B59 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP3 TESTPOINT (unmatched) |
| [B60 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP4 TESTPOINT (unmatched) |
| [B61 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0114](../functional_block_test_contact/example/example_0114/README.md) | TP10 TESTPOINTROUND1.5MM (unmatched) |
| [B62 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0115](../functional_block_test_contact/example/example_0115/README.md) | TP11 TESTPOINTROUND1.5MM (unmatched) |
| [B63 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0116](../functional_block_test_contact/example/example_0116/README.md) | TP12 TESTPOINTROUND1.5MM (unmatched) |
| [B64 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0117](../functional_block_test_contact/example/example_0117/README.md) | TP13 TESTPOINTROUND1.5MM (unmatched) |
| [B65 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0118](../functional_block_test_contact/example/example_0118/README.md) | TP14 TESTPOINTROUND1.5MM (unmatched) |
| [B66 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0119](../functional_block_test_contact/example/example_0119/README.md) | TP24 TESTPOINTROUND1.5MM (unmatched) |
| [B67 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B67)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0360](../functional_block_test_contact/example/example_0360/README.md) | TP7 TESTPOINTROUND1.5MM (unmatched) |
| [B68 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B68)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0120](../functional_block_test_contact/example/example_0120/README.md) | TP8 TESTPOINTROUND1.5MM (unmatched) |
| [B69 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B69)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0121](../functional_block_test_contact/example/example_0121/README.md) | TP9 TESTPOINTROUND1.5MM (unmatched) |
| [B70 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B70)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0001](../functional_block_test_contact/example/example_0001/README.md) | TP5 TESTPOINTROUND2MM (unmatched) |
| [B71 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41bc90&block=B71)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0002](../functional_block_test_contact/example/example_0002/README.md) | TP6 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 and Q2 translate I²C. IC2 scans four rows and four columns. IC3 drives LED1 from LED_3V. LED16 has no downstream pixel.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

71 blocks · 247 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B31) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B32) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B33) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B34) | Keypad extension | SCL and SDA share X2 and the translated controller bus. INT comes from IC2. VIN feeds the pixels. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B36) → [LED2](oomp_normalized/presentation/functional_blocks.html#B44) → [LED3](oomp_normalized/presentation/functional_blocks.html#B45) → [LED4](oomp_normalized/presentation/functional_blocks.html#B46) → [LED5](oomp_normalized/presentation/functional_blocks.html#B47) → [LED6](oomp_normalized/presentation/functional_blocks.html#B48) → [LED7](oomp_normalized/presentation/functional_blocks.html#B49) → [LED8](oomp_normalized/presentation/functional_blocks.html#B50) → [LED9](oomp_normalized/presentation/functional_blocks.html#B51) → [LED10](oomp_normalized/presentation/functional_blocks.html#B37) → [LED12](oomp_normalized/presentation/functional_blocks.html#B39) → [LED11](oomp_normalized/presentation/functional_blocks.html#B38) → [LED13](oomp_normalized/presentation/functional_blocks.html#B40) → [LED14](oomp_normalized/presentation/functional_blocks.html#B41) → [LED15](oomp_normalized/presentation/functional_blocks.html#B42) → [LED16](oomp_normalized/presentation/functional_blocks.html#B43)

Input side · IC3.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
