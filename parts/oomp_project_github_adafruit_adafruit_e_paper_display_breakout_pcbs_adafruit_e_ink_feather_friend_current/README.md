# Adafruit eInk Feather Friend

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 34 eligible references (79.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 47 footprints. The last render placed 19 component models. Check model coverage for D2, IC5, Q5, U4, R4, SW1, EINK1, MS1, D3, D1, X1, D4, L1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C16, C22, C23, C24 | 9 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C15, C21 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2, D3 | 3 | [`electronic_diode_schottky_sod_123_onsemi_mbr0530t1g`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| D4 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R6, R7, R8 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| U4 | 1 | [`electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn`](https://oom.lt/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$3, U$4 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| EINK1 | EINK_24PIN_CONNECTOR | EINK_24PIN | No supported OOMP component family could be inferred. |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_NOHOLES | FEATHERWING_NOHOLES | No supported OOMP component family could be inferred. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| SW1 | 6mm SMT | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **173 DRC violations** (60 errors and 113 warnings) and **33 unconnected items**. 13 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-E-Paper-Display-Breakout-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_e_ink_feather_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [e_paper](../../navigation/board_pattern/display/e_paper/README.md) / [example_0013](../board_pattern_display_e_paper/example/example_0013/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit e Ink Feather Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0223/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0465/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0185/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0160/README.md) |

**Still to verify** · Check IC5 AXP803 value against AXP083 symbol and Q5 IRLML0100 against IRLML2060 before reuse.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Sram](#circuit-2) | [Removable](#circuit-3) | [Display bias](#circuit-4) | [E paper](#circuit-5) | [GPIO header](#circuit-6) | [GPIO header](#circuit-7) | [SPI header](#circuit-8) | [Feather battery and enable header](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Reset · AXP803 · 6mm SMT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0049](../functional_block_programming_reset/example/example_0049/README.md)<br>↳ Local bypass · C21 10µF · 3.3V to GND (inferred, 3.05 mm) | IC5 AXP803 (unmatched) · [R8 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · SJ5 SOLDERJUMPER_CLOSED (unmatched) |
| [B11 · Local bypass for IC5 (inferred) · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0486](../functional_block_power_supply_bypass/example/example_0486/README.md) | [C21 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0050](../functional_block_programming_reset/example/example_0050/README.md) | SW1 6mm SMT (unmatched) |

<a name="circuit-2"></a>
### Sram · U4 · 23K256-I/SN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sram · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [sram](../../navigation/functional_block/memory/sram/README.md) / [example_0001](../functional_block_memory_sram/example/example_0001/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 1.27 mm) | [U4 23K256-I/SN](https://oom.lt/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn) · SJ2 SOLDERJUMPER_CLOSED (unmatched) · [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B12 · Local bypass for U4 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0487](../functional_block_power_supply_bypass/example/example_0487/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-3"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0027](../functional_block_memory_removable/example/example_0027/README.md) | X1 MICROSD (unmatched) · SJ3 SOLDERJUMPER_CLOSED (unmatched) · [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-4"></a>
### Display bias · Q5 · IRLML0100

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Display bias · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [example_0010](../functional_block_power_supply_display_bias/example/example_0010/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [R4 .47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) · [D3 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [C3 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [D1 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [D2 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-5"></a>
### E paper · EINK1 · EINK_24PIN_CONNECTOR

| Circuit and taxonomy | Components |
|---|---|
| [B5 · E paper · EINK1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [e_paper](../../navigation/functional_block/display/e_paper/README.md) / [example_0013](../functional_block_display_e_paper/example/example_0013/README.md) | EINK1 EINK_24PIN_CONNECTOR (unmatched) · [C2 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · SJ1 SOLDERJUMPER_CLOSED (unmatched) · [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · SJ4 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-6"></a>
### GPIO header · MS1 · 28 pads

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0626](../functional_block_connector_header/example/example_0626/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING_NOHOLES (unmatched) |

<a name="circuit-7"></a>
### GPIO header · JP2 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0627](../functional_block_connector_header/example/example_0627/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X10ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-8"></a>
### SPI header · JP1 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0628](../functional_block_connector_header/example/example_0628/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-9"></a>
### Feather battery and enable header · JP3 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Feather battery and enable header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0629](../functional_block_connector_header/example/example_0629/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C15 · 10uF/10V+

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0485](../functional_block_power_supply_bypass/example/example_0485/README.md) | [C15 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · BUSY0 · TPTP15SQ

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Test contacts · BUSY0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ed2bc&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0241](../functional_block_test_contact/example/example_0241/README.md) | BUSY0 TPTP15SQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SPI host H, I and J select SD, SRAM and display through separate links. K controls D/C. JP1 and JP2 repeat the Feather contacts. BUSY0 exposes display status.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 164 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check IC5 AXP803 value against AXP083 symbol and Q5 IRLML0100 against IRLML2060 before reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B6) | SPI access | Access the synchronous serial bus · Exposes 3.3V, GND, H, I, J, K, MISO and more · connects to U4 23K256-I/SN / X1 MICROSD |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes H, I, J, K · connects to SJ3 SOLDERJUMPER_CLOSED / SJ2 SOLDERJUMPER_CLOSED |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | SPI access | Access the synchronous serial bus · Exposes 3.3V, GND, MISO, MOSI, RESET, SCLK · connects to U4 23K256-I/SN / X1 MICROSD |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Feather battery and enable | These contacts repeat MS1 VBAT and EN. |
<!-- catalogue-blocks:end -->
