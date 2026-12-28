# projects/teensy-based/eagle/teensy-pedal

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

OOMP matched **2 of 22 eligible references (9.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C2 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C3 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C4 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C5 | 1uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| IC1 | LM358 | DIP08 | No supported OOMP component family could be inferred. |
| R1 | 1Meg | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 1Meg | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 22k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | 100K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R6 | 100K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R7 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R8 | 22k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| RV1 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV4 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV5 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | lm7805 | TO-220-ALT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Proto_Pedal)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_pedal_teensy_pedal_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [pedal](../../navigation/board_pattern/audio/pedal/README.md) / [example_0002](../board_pattern_audio_pedal/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="teensy pedal modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0405/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0438/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0572/README.md) |

**Still to verify** · Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. Verify intended placement before reuse. Verify the enclosure outline before using these placements.

[Amplifier](#circuit-1) | [Linear regulator](#circuit-2) | [Potentiometer](#circuit-3)

<a name="circuit-1"></a>
### Amplifier · IC1 · LM358

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0050](../functional_block_audio_amplifier/example/example_0050/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | IC1 LM358 (unmatched) · R1 1Meg (unmatched) · R2 1Meg (unmatched) · C2 10uf (unmatched) · [J1 input](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) · R3 22k (unmatched) · R4 10k (unmatched) · R5 100K (unmatched) · R6 100K (unmatched) · R7 10k (unmatched) · R8 22k (unmatched) · C4 10uf (unmatched) · C5 1uf (unmatched) · [J2 output](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-2"></a>
### Linear regulator · U1 · lm7805

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm7805](../../navigation/functional_block/power_supply/linear_regulator/lm7805/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_lm7805/example/example_0005/README.md)<br>↳ Input bypass · C1 10uf · VCC to GND<br>↳ Output bypass · C3 10uf · 5V to GND | U1 lm7805 (unmatched) · C1 10uf (unmatched) · C3 10uf (unmatched) |

<a name="circuit-3"></a>
### Potentiometer · 5 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Potentiometer · RV1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0028](../functional_block_analog_potentiometer/example/example_0028/README.md) | RV1 10k (unmatched) |
| [B4 · Potentiometer · RV2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0029](../functional_block_analog_potentiometer/example/example_0029/README.md) | RV2 10k (unmatched) |
| [B5 · Potentiometer · RV3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0030](../functional_block_analog_potentiometer/example/example_0030/README.md) | RV3 10k (unmatched) |
| [B6 · Potentiometer · RV4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0031](../functional_block_analog_potentiometer/example/example_0031/README.md) | RV4 10k (unmatched) |
| [B7 · Potentiometer · RV5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b41db7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0032](../functional_block_analog_potentiometer/example/example_0032/README.md) | RV5 10k (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 couples through C2 to the VREF-biased follower. IC1A receives AUDIO-OUT and drives J2 through C5. Wipers N$22 to N$26 have no host endpoints. All five potentiometers lie beyond the original Eagle dimension rectangle.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 54 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. Verify intended placement before reuse. Verify the enclosure outline before using these placements.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B1) | Audio input | Feeds the audio path through coupling capacitor C2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | Audio output | Takes the output through coupling capacitor C5. |
<!-- catalogue-blocks:end -->
