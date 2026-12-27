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

OOMP matched **19 of 22 eligible references (86.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 78 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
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
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | TSH82 | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/TSH82_Configurable_Op_Amp_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tsh82_configurable_op_amp_board_tsh82_configurable_op_amp_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [amplifier](../../navigation/board_pattern/analog/amplifier/README.md) / [sparkfun](../../navigation/board_pattern/analog/amplifier/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="TSH82 Configurable Op Amp Board modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reference bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [voltage_divider](../../navigation/functional_block/analog/voltage_divider/README.md) / [sparkfun](../../navigation/functional_block/analog/voltage_divider/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/analog/voltage_divider/sparkfun/spar_0da52a/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Feedback pair](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/analog/rc_filter/sparkfun/spar_0da52a/README.md) | [R7 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · C4 DNP (unmatched) |
| [B3 · Feedback pair](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/sparkfun/README.md) / [spar_0da52a_b3](../../navigation/functional_block/analog/rc_filter/sparkfun/spar_0da52a_b3/README.md) | [R9 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · C5 DNP (unmatched) |
| [B4 · Tsh82](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [tsh82](../../navigation/functional_block/analog/amplifier/tsh82/README.md) / [sparkfun](../../navigation/functional_block/analog/amplifier/tsh82/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/analog/amplifier/tsh82/sparkfun/spar_0da52a/README.md) | U1 TSH82 (unmatched) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0da52a/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0da52a_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0da52a_b6/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0da52a_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0da52a_b7/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0da52a_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0da52a_b8/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0da52a_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0da52a_b9/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0da52a_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0da52a_b10/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/analog/resistor/sparkfun/spar_0da52a/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0da52a_b12](../../navigation/functional_block/analog/resistor/sparkfun/spar_0da52a_b12/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0da52a_b13](../../navigation/functional_block/analog/resistor/sparkfun/spar_0da52a_b13/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0da52a_b14](../../navigation/functional_block/analog/resistor/sparkfun/spar_0da52a_b14/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0da52a_b15](../../navigation/functional_block/analog/resistor/sparkfun/spar_0da52a_b15/README.md) | [R10 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0da52a_b16](../../navigation/functional_block/analog/resistor/sparkfun/spar_0da52a_b16/README.md) | [R8 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a/README.md) | JP10 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B18 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b18](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b18/README.md) | JP5 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B19 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b19](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b19/README.md) | JP6 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B20 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b20](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b20/README.md) | JP7 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B21 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b21](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b21/README.md) | JP8 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B22 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b22](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b22/README.md) | JP9 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B23 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b23](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b23/README.md) | JP1 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B24 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b24](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b24/README.md) | JP2 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B25 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b25](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b25/README.md) | JP3 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B26 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0da52a_b26](../../navigation/functional_block/configuration/strap/sparkfun/spar_0da52a_b26/README.md) | JP4 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Dual amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0da52a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0da52a](../../navigation/functional_block/connector/header/sparkfun/spar_0da52a/README.md) | [J1 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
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
