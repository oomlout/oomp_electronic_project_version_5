# Adafruit STEMMA Speaker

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

OOMP matched **10 of 13 eligible references (76.9%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C9, C13 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C15 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr`](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| U$9, U$10, U$11, U$12 | 4 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SENSE0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| U$13 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-STEMMA-Speaker-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89e5b9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_speaker_pcb_adafruit_stemma_speaker_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [speaker](../../navigation/board_pattern/audio/speaker/README.md) / [example_0001](../board_pattern_audio_speaker/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit STEMMA Speaker modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0496/README.md) |

[Amplifier](#circuit-1) | [Sew tabs](#circuit-2) | [Audio](#circuit-3) | [Power and data · JST PH](#circuit-4)

<a name="circuit-1"></a>
### Amplifier · U5 · PAM8302AASCR

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89e5b9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0020](../functional_block_audio_amplifier/example/example_0020/README.md)<br>↳ Local bypass · C15 10uF · VDD to GND | [U5 PAM8302AASCR](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) · VR2 10K trim (unmatched) · [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Sew tabs · TP1 · SEWTAPPCB_ALLIGATOR

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89e5b9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0010](../functional_block_connector_sew_tab/example/example_0010/README.md) | TP1 SEWTAPPCB_ALLIGATOR (unmatched) · TP2 SEWTAPPCB_ALLIGATOR (unmatched) · TP3 SEWTAPPCB_ALLIGATOR (unmatched) |

<a name="circuit-3"></a>
### Audio · U$13 · CON_MOLEX_2P

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Audio · U$13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89e5b9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0018](../functional_block_connector_audio/example/example_0018/README.md) | U$13 CON_MOLEX_2P (unmatched) |

<a name="circuit-4"></a>
### Power and data · JST PH · SENSE0 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data · JST PH · SENSE0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89e5b9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0034](../functional_block_connector_jst/example/example_0034/README.md)<br>SENSE0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | SENSE0 JST PH 3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SENSE aliases SENSE0. TP1–3 share GND, VDD and SIG. U$13 carries SPKR+ and SPKR- directly. SD shares VDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 31 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
