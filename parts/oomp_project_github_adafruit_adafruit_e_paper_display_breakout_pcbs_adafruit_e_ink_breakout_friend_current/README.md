# Adafruit eInk Breakout Friend

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 32 eligible references (87.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 37 footprints. The last render placed 20 component models. Check model coverage for D1, U4, R4, D2, U1, R2, D3, EINK2, L1, Q5. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C7, C16, C22, C23, C24 | 10 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C15, C20, C21 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2, D3 | 3 | [`electronic_diode_schottky_sod_123_onsemi_mbr0530t1g`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R5, R6 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R4 | 1 | [`electronic_resistor_0805_3_ohm`](https://oom.lt/electronic_resistor_0805_3_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U4 | 1 | [`electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn`](https://oom.lt/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$3, U$4 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| EINK2 | EINK_24PIN_CONNECTOR | EINK_24PIN | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | 74LCX245 | TSSOP20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **118 DRC violations** (29 errors and 89 warnings) and **35 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-E-Paper-Display-Breakout-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_breakout_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [e_paper](../../navigation/board_pattern/display/e_paper/README.md) / [example_0014](../board_pattern_display_e_paper/example/example_0014/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit e Ink Breakout Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0332/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0423/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0453/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0592/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0275/README.md) |

[E paper](#circuit-1) | [Display bias](#circuit-2) | [Linear regulator](#circuit-3) | [Buffer](#circuit-4) | [Enable pullup](#circuit-5) | [Pullup](#circuit-6) | [SPI header](#circuit-7) | [Sram](#circuit-8) | [3.3V rail bypass](#circuit-9) | [Reset bias](#circuit-10)

<a name="circuit-1"></a>
### E paper · EINK2 · EINK_24PIN_CONNECTOR

| Circuit and taxonomy | Components |
|---|---|
| [B1 · E paper · EINK2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [e_paper](../../navigation/functional_block/display/e_paper/README.md) / [example_0014](../functional_block_display_e_paper/example/example_0014/README.md) | EINK2 EINK_24PIN_CONNECTOR (unmatched) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-2"></a>
### Display bias · Q5 · IRLML0100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Display bias · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [example_0011](../functional_block_power_supply_display_bias/example/example_0011/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [D2 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [D3 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R2 0.47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) · [R4 3 ohm](https://oom.lt/electronic_resistor_0805_3_ohm) · SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U2 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0051](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0051/README.md)<br>↳ Input bypass · C20 10µF · VIN to GND<br>↳ Output bypass · C1 1uF · 3.3V to GND<br>↳ Output bypass · C21 10µF · 3.3V to GND | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C20 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C21 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-4"></a>
### Buffer · U1 · 74LCX245

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Buffer · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74lcx245](../../navigation/functional_block/communication/buffer/74lcx245/README.md) / [example_0001](../functional_block_communication_buffer_74lcx245/example/example_0001/README.md) | U1 74LCX245 (unmatched) |

<a name="circuit-5"></a>
### Enable pullup · R1 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Enable pullup · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pullup](../../navigation/functional_block/configuration/enable_pullup/README.md) / [example_0003](../functional_block_configuration_enable_pullup/example/example_0003/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-6"></a>
### Pullup · 2 × 100K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pullup · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0017](../functional_block_configuration_pullup/example/example_0017/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Pullup · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0018](../functional_block_configuration_pullup/example/example_0018/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-7"></a>
### SPI header · JP1 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0960](../functional_block_connector_header/example/example_0960/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-8"></a>
### Sram · U4 · 23K256-I/SN

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Sram · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [sram](../../navigation/functional_block/memory/sram/README.md) / [spi](../../navigation/functional_block/memory/sram/spi/README.md) / [example_0004](../functional_block_memory_sram_spi/example/example_0004/README.md) | [U4 23K256-I/SN](https://oom.lt/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn) |

<a name="circuit-9"></a>
### 3.3V rail bypass · C15 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0748](../functional_block_power_supply_bypass/example/example_0748/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-10"></a>
### Reset bias · R6 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b95aa8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0034](../functional_block_programming_reset_bias/example/example_0034/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

EINK2 drives Q5 via GDR. L1 is marked 10uH. RESE returns through R2 with an optional R4 path through SJ1. U4 is marked 23K256-I/SN. Verify fitted panel and logic variant.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 122 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | E-paper and SRAM SPI | MOSI and SCLK share a buffer. DISPCS, SRAMCS select targets. BUSY and MISO return directly. ENABLE reaches U2. |
<!-- catalogue-blocks:end -->
