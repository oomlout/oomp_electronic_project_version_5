# Hardware/SparkFun_Noisy_Cricket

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

OOMP matched **13 of 19 eligible references (68.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | PANASONIC_D | Component family was inferred, but package size was not. |
| C4 | 100uF | PANASONIC_D | Component family was inferred, but package size was not. |
| POT1 | 20k | POT-DUAL-SWITCH-PTH | No supported OOMP component family could be inferred. |
| R7 |   | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R8 |   | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| U1 | LM4853 | TFSOP-10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Noisy_Cricket-1.5W_Stereo_Amplifier_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac7323) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_noisy_cricket_1_5_w_stereo_amplifier_breakout_spark_fun_noisy_cricket_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Noisy Cricket modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LM4853 control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac7323&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [sparkfun](../../navigation/functional_block/audio/amplifier/sparkfun/README.md) / [spar_ac7323](../../navigation/functional_block/audio/amplifier/sparkfun/spar_ac7323/README.md) | U1 LM4853 (unmatched) · POT1 20k (unmatched) · JP1 JUMPER-SMT_2_NO_NO-SILK (unmatched) · [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B2 · Left input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac7323&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [sparkfun](../../navigation/functional_block/audio/input/sparkfun/README.md) / [spar_ac7323](../../navigation/functional_block/audio/input/sparkfun/spar_ac7323/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · R7   (unmatched) |
| [B3 · Right input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac7323&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [sparkfun](../../navigation/functional_block/audio/input/sparkfun/README.md) / [spar_ac7323_b3](../../navigation/functional_block/audio/input/sparkfun/spar_ac7323_b3/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · R8   (unmatched) |
| [B4 · Stereo outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac7323&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output](../../navigation/functional_block/audio/output/README.md) / [sparkfun](../../navigation/functional_block/audio/output/sparkfun/README.md) / [spar_ac7323](../../navigation/functional_block/audio/output/sparkfun/spar_ac7323/README.md) | C3 100uF (unmatched) · C4 100uF (unmatched) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP2 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Stereo and mono audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac7323&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ac7323](../../navigation/functional_block/connector/header/sparkfun/spar_ac7323/README.md) | [J1 CONN_10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

POT1 combines two feedback controls with VIN to VCC switch. JP1 can ground HP-IN and JP2 bypass C3. R7/R8 parallel R1/R2 but values and fit unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B5) | Stereo and mono audio | LIN/RIN via C1/C2. LOUT/ROUT via C3/C4, JP2 can bypass C3. MONO_OUT reaches BTL. POT1 switches VIN to VCC. |
<!-- catalogue-blocks:end -->
