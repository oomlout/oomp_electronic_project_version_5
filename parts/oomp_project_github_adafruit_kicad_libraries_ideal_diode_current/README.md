# design_blocks/Espressif.kicad_blocks/Ideal Diode.kicad_block/Ideal Diode

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_kicad_libraries_ideal_diode_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board |
| :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 5 footprints. The last render placed 3 component models. Check model coverage for Q2, Q1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C34 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C35 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |
| R7 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0402_51000_ohm`](https://oom.lt/electronic_resistor_0402_51000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |
| R10 | 1 | [`electronic_resistor_0402_51000_ohm`](https://oom.lt/electronic_resistor_0402_51000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | MBT3906DW1 | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| Q2 | AO3401A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | MBT3906DW1 | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| Q4 | AO3401A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/kicad-libraries)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eee778) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_kicad_libraries_ideal_diode_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [switch](../../navigation/board_pattern/power/switch/README.md) / [ideal_diode](../../navigation/board_pattern/power/switch/ideal_diode/README.md) / [example_0003](../board_pattern_power_switch_ideal_diode/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Ideal Diode modules">](oomp_normalized/presentation/module_square.svg)

**Still to verify** · Keep the block local to its source sheet. Require an actual host design for board boundaries and external wiring.

[Capacitor](#circuit-1) | [Transistor](#circuit-2) | [Rail bias](#circuit-3)

<a name="circuit-1"></a>
### Capacitor · C34 · 1uF/16V(10%)

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor · C34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eee778&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0537](../functional_block_analog_capacitor/example/example_0537/README.md) | [C34 1uF/16V(10%)](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-2"></a>
### Transistor · MBT3906DW1 · AO3401A

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eee778&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0079](../functional_block_analog_transistor/example/example_0079/README.md) | Q1 MBT3906DW1 (unmatched) |
| [B3 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eee778&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0080](../functional_block_analog_transistor/example/example_0080/README.md) | Q2 AO3401A (unmatched) |

<a name="circuit-3"></a>
### Rail bias · 10K(1%) · 51K(1%)

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eee778&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0654](../functional_block_analog_rail_bias/example/example_0654/README.md) | [R7 10K(1%)](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B5 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eee778&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0655](../functional_block_analog_rail_bias/example/example_0655/README.md) | [R8 51K(1%)](https://oom.lt/electronic_resistor_0402_51000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Ideal Diode is a library block. Five path UUIDs resolve all five renamed references, including both units of Q3 in one Q1 package. All 15 terminals agree.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 15 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Keep the block local to its source sheet. Require an actual host design for board boundaries and external wiring.
<!-- catalogue-blocks:end -->
