# Hardware/SparkFun_Analog_MEMS_Microphone_Breakout_ICS40180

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

OOMP matched **10 of 11 eligible references (90.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_27_pico_farad`](https://oom.lt/electronic_capacitor_0603_27_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_300000_ohm`](https://oom.lt/electronic_resistor_0603_300000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344`](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | ICS40180 | ICS40180 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Analog_MEMS_Microphone_Breakout_ICS-40180)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb7747) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_analog_mems_microphone_breakout_ics_40180_spark_fun_analog_mems_microphone_breakout_ics40180_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [microphone](../../navigation/board_pattern/audio/microphone/README.md) / [example_0009](../board_pattern_audio_microphone/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Analog MEMS Microphone Breakout ICS40180 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0842/README.md) |

[Microphone](#circuit-1) | [Amplifier](#circuit-2) | [Amplified mic output header](#circuit-3)

<a name="circuit-1"></a>
### Microphone · U2 · ICS40180

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microphone · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb7747&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0035](../functional_block_audio_microphone/example/example_0035/README.md)<br>↳ Local bypass · C4 0.1uF · VCC to GND | U2 ICS40180 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Amplifier · U1 · OPA344

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb7747&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0054](../functional_block_audio_amplifier/example/example_0054/README.md) | [U1 OPA344](https://oom.lt/electronic_ic_amplifier_operational_amplifier_sot_23_5_texas_instruments_opa344) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 300k](https://oom.lt/electronic_resistor_0603_300000_ohm) · [C3 27pF](https://oom.lt/electronic_capacitor_0603_27_pico_farad) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Amplified mic output header · JP1 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplified mic output header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb7747&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2856](../functional_block_connector_header/example/example_2856/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 CONN_031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ICS40180 with 4.7k input, 300k and 27 pF feedback. R1 and R2 bias OPA344 +IN. C2 shunts that tap.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 29 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Amplified mic output | AUD on pin 3 comes from OPA344 OUT with R4 and C3 feedback. Pins 1 and 2 carry VCC and GND. |
<!-- catalogue-blocks:end -->
