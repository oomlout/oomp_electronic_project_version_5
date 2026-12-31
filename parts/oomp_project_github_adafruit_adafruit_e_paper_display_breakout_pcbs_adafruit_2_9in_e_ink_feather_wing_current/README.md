# Adafruit 2.9in eInk FeatherWing

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_feather_wing_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_feather_wing_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 36 eligible references (72.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 59 footprints. The last render placed 16 component models. Check model coverage for SW1, X1, IC5, U4, MS1, D2, R4, SW4, SW2, SW3, L1, D3, Q5, D1, D4, EINK1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C16, C22, C23, C24 | 9 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C15, C21 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2, D3 | 3 | [`electronic_diode_schottky_sod_123_onsemi_mbr0530t1g`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| D4 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R6, R7, R8 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| U4 | 1 | [`electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn`](https://oom.lt/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| U$3, U$4, U$5, U$6 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| EINK1 | EINK_24PIN_290IN | EINK_290IN | No supported OOMP component family could be inferred. |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_SMTDUALNOHOLES | FEATHERWING_SMT_NOHOLES | No supported OOMP component family could be inferred. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| SW1 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **302 DRC violations** (64 errors and 238 warnings) and **42 unconnected items**. 28 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-E-Paper-Display-Breakout-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [e_paper](../../navigation/board_pattern/display/e_paper/README.md) / [example_0007](../board_pattern_display_e_paper/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 2.9in e Ink Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0077/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0005/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0179/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0062/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0060/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [E paper](#circuit-2) | [Display bias](#circuit-3) | [Rail bias](#circuit-4) | [Strap](#circuit-5) | [Power and data header](#circuit-6) | [Switch](#circuit-7) | [Removable](#circuit-8) | [Sram](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Reset · IC5 · AXP803

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0020](../functional_block_programming_reset/example/example_0020/README.md) | IC5 AXP803 (unmatched) · [R8 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-2"></a>
### E paper · EINK1 · EINK_24PIN_290IN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · E paper · EINK1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [e_paper](../../navigation/functional_block/display/e_paper/README.md) / [example_0007](../functional_block_display_e_paper/example/example_0007/README.md) | EINK1 EINK_24PIN_290IN (unmatched) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-3"></a>
### Display bias · Q5 · IRLML0100

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Display bias · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [example_0005](../functional_block_power_supply_display_bias/example/example_0005/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [D2 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [D3 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0530t1g) · [C3 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R4 .47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) |

<a name="circuit-4"></a>
### Rail bias · 3 × 100K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0157](../functional_block_analog_rail_bias/example/example_0157/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B5 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0158](../functional_block_analog_rail_bias/example/example_0158/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0159](../functional_block_analog_rail_bias/example/example_0159/README.md) | [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-5"></a>
### Strap · 4 × SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0076](../functional_block_configuration_strap/example/example_0076/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B8 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0078](../functional_block_configuration_strap/example/example_0078/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B9 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0079](../functional_block_configuration_strap/example/example_0079/README.md) | SJ3 SOLDERJUMPER_CLOSED (unmatched) |
| [B10 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0077](../functional_block_configuration_strap/example/example_0077/README.md) | SJ4 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-6"></a>
### Power and data header · MS1 · 56 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0002](../functional_block_connector_feather/example/example_0002/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 FEATHERWING_SMTDUALNOHOLES (unmatched) |

<a name="circuit-7"></a>
### Switch · 4 × SWITCH_SPST_TACT_RA

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0092](../functional_block_input_switch/example/example_0092/README.md) | SW1 SWITCH_SPST_TACT_RA (unmatched) |
| [B13 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0093](../functional_block_input_switch/example/example_0093/README.md) | SW2 SWITCH_SPST_TACT_RA (unmatched) |
| [B14 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0094](../functional_block_input_switch/example/example_0094/README.md) | SW3 SWITCH_SPST_TACT_RA (unmatched) |
| [B15 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0095](../functional_block_input_switch/example/example_0095/README.md) | SW4 SWITCH_SPST_TACT_RA (unmatched) |

<a name="circuit-8"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0013](../functional_block_memory_removable/example/example_0013/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-9"></a>
### Sram · U4 · 23K256-I/SN

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Sram · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [sram](../../navigation/functional_block/memory/sram/README.md) / [spi](../../navigation/functional_block/memory/sram/spi/README.md) / [example_0002](../functional_block_memory_sram_spi/example/example_0002/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 1.49 mm) | [U4 23K256-I/SN](https://oom.lt/electronic_ic_memory_serial_sram_256_kilobit_soic_8_microchip_23k256_i_sn) |
| [B20 · Local bypass for U4 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0032](../functional_block_power_supply_bypass/example/example_0032/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-10"></a>
### 3.3V rail bypass · 10uF/10V+ · 10µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0031](../functional_block_power_supply_bypass/example/example_0031/README.md) | [C15 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · 3.3V rail bypass · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0265](../functional_block_power_supply_bypass/example/example_0265/README.md) | [C21 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · 13 × TPTP15SQ

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Test contacts · BUSY0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0080](../functional_block_test_contact/example/example_0080/README.md) | BUSY0 TPTP15SQ (unmatched) |
| [B22 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0076](../functional_block_test_contact/example/example_0076/README.md) | TP1 TPTP15SQ (unmatched) |
| [B23 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0082](../functional_block_test_contact/example/example_0082/README.md) | TP11 TPTP15SQ (unmatched) |
| [B24 · Test contacts · TP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0083](../functional_block_test_contact/example/example_0083/README.md) | TP12 TPTP15SQ (unmatched) |
| [B25 · Test contacts · TP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0084](../functional_block_test_contact/example/example_0084/README.md) | TP13 TPTP15SQ (unmatched) |
| [B26 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0077](../functional_block_test_contact/example/example_0077/README.md) | TP2 TPTP15SQ (unmatched) |
| [B27 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0086](../functional_block_test_contact/example/example_0086/README.md) | TP3 TPTP15SQ (unmatched) |
| [B28 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0087](../functional_block_test_contact/example/example_0087/README.md) | TP4 TPTP15SQ (unmatched) |
| [B29 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0078](../functional_block_test_contact/example/example_0078/README.md) | TP5 TPTP15SQ (unmatched) |
| [B30 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0089](../functional_block_test_contact/example/example_0089/README.md) | TP6 TPTP15SQ (unmatched) |
| [B31 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0090](../functional_block_test_contact/example/example_0090/README.md) | TP7 TPTP15SQ (unmatched) |
| [B32 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0091](../functional_block_test_contact/example/example_0091/README.md) | TP8 TPTP15SQ (unmatched) |
| [B33 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0092](../functional_block_test_contact/example/example_0092/README.md) | TP9 TPTP15SQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q5 switches L1 under GDR control. RESE returns via R4. U4 23K256-I/SN and the card have separate select links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 186 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B11) | Feather e-paper interface | MISO, MOSI and SCLK serve the display, SRAM and card paths. Check the select links. |
<!-- catalogue-blocks:end -->
