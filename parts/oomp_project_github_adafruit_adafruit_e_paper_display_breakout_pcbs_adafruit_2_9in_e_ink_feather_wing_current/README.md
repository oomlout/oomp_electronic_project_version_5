# Adafruit 2.9in eInk FeatherWing

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_feather_wing_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_9in_e_ink_feather_wing_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 36 eligible references (58.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 59 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C16, C22, C23, C24 | 9 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C15, C21 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R6, R7, R8 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$4, U$5, U$6 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR0530 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR0530 | SOD-123 | Component family was inferred, but package size was not. |
| D3 | MBR0530 | SOD-123 | Component family was inferred, but package size was not. |
| EINK1 | EINK_24PIN_290IN | EINK_290IN | No supported OOMP component family could be inferred. |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_SMTDUALNOHOLES | FEATHERWING_SMT_NOHOLES | No supported OOMP component family could be inferred. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| R4 | .47ohm | 0805_10MGAP | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_SPST_TACT_RA | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| U4 | 23K256-I/SN | SOIC8_150MIL | No supported OOMP component family could be inferred. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 2.9in e Ink Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/programming/reset/adafruit/adaf_322084/README.md) | IC5 AXP803 (unmatched) · [R8 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · E-paper bias pins](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [eink](../../navigation/functional_block/display/eink/README.md) / [adafruit](../../navigation/functional_block/display/eink/adafruit/README.md) / [adaf_301115](../../navigation/functional_block/display/eink/adafruit/adaf_301115/README.md) | EINK1 EINK_24PIN_290IN (unmatched) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Gate rail converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [adafruit](../../navigation/functional_block/power_supply/display_bias/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/power_supply/display_bias/adafruit/adaf_322084/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D2 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D3 MBR0530](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C3 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R4 .47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) (candidate) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0ab7f0/README.md) | [C15 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_322084/README.md) | [C21 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0ab7f0_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0ab7f0_b13/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_322084/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_322084_b5](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_322084_b5/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_322084_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_322084_b6/README.md) | [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/configuration/strap/adafruit/adaf_322084/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_322084_b8](../../navigation/functional_block/configuration/strap/adafruit/adaf_322084_b8/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_322084_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_322084_b9/README.md) | SJ3 SOLDERJUMPER_CLOSED (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_322084_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_322084_b10/README.md) | SJ4 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_301115](../../navigation/functional_block/connector/feather/adafruit/adaf_301115/README.md) | MS1 FEATHERWING_SMTDUALNOHOLES (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_301115](../../navigation/functional_block/input/switch/adafruit/adaf_301115/README.md) | SW1 SWITCH_SPST_TACT_RA (unmatched) |
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_301115_b13](../../navigation/functional_block/input/switch/adafruit/adaf_301115_b13/README.md) | SW2 SWITCH_SPST_TACT_RA (unmatched) |
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_301115_b14](../../navigation/functional_block/input/switch/adafruit/adaf_301115_b14/README.md) | SW3 SWITCH_SPST_TACT_RA (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_301115_b15](../../navigation/functional_block/input/switch/adafruit/adaf_301115_b15/README.md) | SW4 SWITCH_SPST_TACT_RA (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/memory/removable/adafruit/adaf_322084/README.md) | X1 MICROSD (unmatched) |
| [B17 · Spi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [sram](../../navigation/functional_block/memory/sram/README.md) / [spi](../../navigation/functional_block/memory/sram/spi/README.md) / [adafruit](../../navigation/functional_block/memory/sram/spi/adafruit/README.md) / [adaf_301115](../../navigation/functional_block/memory/sram/spi/adafruit/adaf_301115/README.md) | U4 23K256-I/SN (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/test/contact/adafruit/adaf_322084/README.md) | BUSY0 TPTP15SQ (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_301115](../../navigation/functional_block/test/contact/adafruit/adaf_301115/README.md) | TP1 TPTP15SQ (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b20](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b20/README.md) | TP11 TPTP15SQ (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b21](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b21/README.md) | TP12 TPTP15SQ (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b22](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b22/README.md) | TP13 TPTP15SQ (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_301115_b26](../../navigation/functional_block/test/contact/adafruit/adaf_301115_b26/README.md) | TP2 TPTP15SQ (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b24](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b24/README.md) | TP3 TPTP15SQ (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b25](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b25/README.md) | TP4 TPTP15SQ (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_301115_b29](../../navigation/functional_block/test/contact/adafruit/adaf_301115_b29/README.md) | TP5 TPTP15SQ (unmatched) |
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b27](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b27/README.md) | TP6 TPTP15SQ (unmatched) |
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b28](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b28/README.md) | TP7 TPTP15SQ (unmatched) |
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b29](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b29/README.md) | TP8 TPTP15SQ (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=301115&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_322084_b30](../../navigation/functional_block/test/contact/adafruit/adaf_322084_b30/README.md) | TP9 TPTP15SQ (unmatched) |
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
