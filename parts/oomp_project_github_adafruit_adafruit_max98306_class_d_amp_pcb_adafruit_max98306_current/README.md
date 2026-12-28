# Adafruit MAX98306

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

OOMP matched **13 of 17 eligible references (76.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$6, U$7 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | OUTL | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| J2 | OUTR | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| JP1 | PINHD-2X4 | 2X04 | No supported OOMP component family could be inferred. |
| U1 | MAX98306ETD+T | TDFN14_3X3MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX98306-Class-D-Amp-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c23608) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max98306_class_d_amp_pcb_adafruit_max98306_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0039](../board_pattern_audio/example/example_0039/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MAX98306 modules">](oomp_normalized/presentation/module_square.svg)

[Amplifier](#circuit-1) | [Mode](#circuit-2) | [Stereo inputs and gain header](#circuit-3) | [Terminal](#circuit-4)

<a name="circuit-1"></a>
### Amplifier · U1 · MAX98306ETD+T

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c23608&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0031](../functional_block_audio_amplifier/example/example_0031/README.md) | U1 MAX98306ETD+T (unmatched) · [C2 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C1 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Mode · JP1 · PINHD-2X4

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Mode · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c23608&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0032](../functional_block_configuration_mode/example/example_0032/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP1 PINHD-2X4 (unmatched) · [R1 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R4 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-3"></a>
### Stereo inputs and gain header · JP3 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Stereo inputs and gain header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c23608&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1003](../functional_block_connector_header/example/example_1003/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-4"></a>
### Terminal · OUTL · OUTR

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c23608&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0126](../functional_block_connector_terminal/example/example_0126/README.md) | J1 OUTL (unmatched) |
| [B5 · Terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c23608&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0127](../functional_block_connector_terminal/example/example_0127/README.md) | J2 OUTR (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 order L- then L+, J2 R+ then R-. LOUT+ and ROUT- polygons have no contacts. Follow actual OUTL+ and OUTR- nets. JP1 shunts unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 56 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Gain straps | Even pads reach GAIN1. Pins 1 and 5 use 100k to VDD and GND. Pins 3 and 7 are direct. Shunts unknown. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Stereo inputs and gain | IN_LEFT± and IN_RIGHT± couple via C2–5. GAIN2 reaches GAIN1 via R1. SHUTDOWN pulls to VDD. |
<!-- catalogue-blocks:end -->
