# Hardware/TSH82_Configurable_Op_Amp_Board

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

OOMP matched **21 of 22 eligible references (95.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 78 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C2, C10 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8, C9 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9, R10 | 4 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | TSH82 | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/TSH82_Configurable_Op_Amp_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tsh82_configurable_op_amp_board_tsh82_configurable_op_amp_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [amplifier](../../navigation/board_pattern/analog/amplifier/README.md) / [example_0001](../board_pattern_analog_amplifier/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="TSH82 Configurable Op Amp Board modules">](oomp_normalized/presentation/module_square.svg)

[Voltage divider](#circuit-1) | [RC filter](#circuit-2) | [Amplifier](#circuit-3) | [Capacitor](#circuit-4) | [Resistor](#circuit-5) | [Strap](#circuit-6) | [Power and data header](#circuit-7)

<a name="circuit-1"></a>
### Voltage divider · R1 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Voltage divider · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [voltage_divider](../../navigation/functional_block/analog/voltage_divider/README.md) / [example_0002](../functional_block_analog_voltage_divider/example/example_0002/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### RC filter · 2 × 47k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RC filter · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0002](../functional_block_analog_rc_filter/example/example_0002/README.md) | [R7 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · C4 DNP (unmatched) |
| [B3 · RC filter · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0003](../functional_block_analog_rc_filter/example/example_0003/README.md) | [R9 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · C5 DNP (unmatched) |

<a name="circuit-3"></a>
### Amplifier · U1 · TSH82

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [tsh82](../../navigation/functional_block/analog/amplifier/tsh82/README.md) / [example_0001](../functional_block_analog_amplifier_tsh82/example/example_0001/README.md) | U1 TSH82 (unmatched) |

<a name="circuit-4"></a>
### Capacitor · 4 × 1.0uF · 0.1uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0794](../functional_block_analog_capacitor/example/example_0794/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0796](../functional_block_analog_capacitor/example/example_0796/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B7 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0797](../functional_block_analog_capacitor/example/example_0797/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0798](../functional_block_analog_capacitor/example/example_0798/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0799](../functional_block_analog_capacitor/example/example_0799/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0795](../functional_block_analog_capacitor/example/example_0795/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-5"></a>
### Resistor · 4 × 10k · 2 × 47k

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0474](../functional_block_analog_resistor/example/example_0474/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0475](../functional_block_analog_resistor/example/example_0475/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0476](../functional_block_analog_resistor/example/example_0476/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0477](../functional_block_analog_resistor/example/example_0477/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0478](../functional_block_analog_resistor/example/example_0478/README.md) | [R10 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B16 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0479](../functional_block_analog_resistor/example/example_0479/README.md) | [R8 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |

<a name="circuit-6"></a>
### Strap · 6 × JUMPER-SMT_2_NO_SILK · 4 × JUMPER-SMT_3_1-NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Strap · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0479](../functional_block_configuration_strap/example/example_0479/README.md) | JP10 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B18 · Strap · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0480](../functional_block_configuration_strap/example/example_0480/README.md) | JP5 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B19 · Strap · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0481](../functional_block_configuration_strap/example/example_0481/README.md) | JP6 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B20 · Strap · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0482](../functional_block_configuration_strap/example/example_0482/README.md) | JP7 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B21 · Strap · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0483](../functional_block_configuration_strap/example/example_0483/README.md) | JP8 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B22 · Strap · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0484](../functional_block_configuration_strap/example/example_0484/README.md) | JP9 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B23 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0485](../functional_block_configuration_strap/example/example_0485/README.md) | JP1 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B24 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0486](../functional_block_configuration_strap/example/example_0486/README.md) | JP2 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B25 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0487](../functional_block_configuration_strap/example/example_0487/README.md) | JP3 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B26 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0488](../functional_block_configuration_strap/example/example_0488/README.md) | JP4 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

<a name="circuit-7"></a>
### Power and data header · J1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Power and data header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1392](../functional_block_connector_header/example/example_1392/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J1 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Each TSH82 channel has input bypass links and a separate feedback pair. Check VREF selection on both channels.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B27) | Dual amplifier | Both input pairs reach selectable networks. OUT1 and OUT2 return beside VCC, VNEG and VREF. |
<!-- catalogue-blocks:end -->
