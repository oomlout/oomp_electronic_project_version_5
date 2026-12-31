# HiFiAudioCodecModule

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mick_mad_hi_fi_audio_codec_module_hi_fi_audio_codec_module_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mick_mad_hi_fi_audio_codec_module_hi_fi_audio_codec_module_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **11 of 22 eligible references (50.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_20000_ohm`](https://oom.lt/electronic_resistor_0402_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7, R8 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 10u | HiFiAudioCodecModule-footprints:CAP_ELEC_SMD_3x5mm | Component family was inferred, but package size was not. |
| C5 | 10u | HiFiAudioCodecModule-footprints:CAP_ELEC_SMD_3x5mm | Component family was inferred, but package size was not. |
| C6 | 1u | HiFiAudioCodecModule-footprints:CAP_ELEC_SMD_3x5mm | Component family was inferred, but package size was not. |
| C7 | 10u | HiFiAudioCodecModule-footprints:C_Radial_D5_L11_P2-bipolar | Component family was inferred, but package size was not. |
| C8 | 10u | HiFiAudioCodecModule-footprints:C_Radial_D5_L11_P2-bipolar | Component family was inferred, but package size was not. |
| C9 | 1u | HiFiAudioCodecModule-footprints:C_Radial_D5_L11_P2-bipolar | Component family was inferred, but package size was not. |
| C10 | 1u | HiFiAudioCodecModule-footprints:C_Radial_D5_L11_P2-bipolar | Component family was inferred, but package size was not. |
| P1 | CONN_01X06 | HiFiAudioCodecModule-footprints:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P2 | CONN_01X06 | HiFiAudioCodecModule-footprints:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P3 | CONN_02X05 | HiFiAudioCodecModule-footprints:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| U1 | AK4558EN | HiFiAudioCodecModule-footprints:QFN-28-2xEP_5x5mm_Pitch0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/MickMad/HiFiAudioCodecModule)


<!-- square:start -->
## Inside the board

[board_pattern_audio_codec](../board_pattern_audio_codec/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [AK4558EN codec](oomp_normalized/presentation/modules/B1.svg) | [functional_block_audio_codec](../functional_block_audio_codec/README.md) | U1, C1, C2, C3, C4, C5, C6 |
| [Digital audio and control](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_header_data](../functional_block_connector_header_data/README.md) | P1, P2, R5, R6 |
| [Address straps](oomp_normalized/presentation/modules/B3.svg) | [functional_block_configuration_jumper](../functional_block_configuration_jumper/README.md) | JP1, JP2, R7, R8 |
| [Stereo inputs](oomp_normalized/presentation/modules/B4.svg) | [functional_block_audio_input](../functional_block_audio_input/README.md) | C7, C8 |
| [Stereo outputs](oomp_normalized/presentation/modules/B5.svg) | [functional_block_audio_output](../functional_block_audio_output/README.md) | C9, C10, R1, R2, R3, R4 |
| [Analogue header](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_header_data](../functional_block_connector_header_data/README.md) | P3 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at d657f18d5f](https://github.com/MickMad/HiFiAudioCodecModule/tree/d657f18d5f5902ce40647446b40a03cc39384498) · [Source manifest](../../config/part_details/oomp_project_github_mick_mad_hi_fi_audio_codec_module_hi_fi_audio_codec_module_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 11 placements, 0 missing models and 0 placements to review. 11 footprints remain unmatched.

Original design from [MickMad/HiFiAudioCodecModule](https://github.com/MickMad/HiFiAudioCodecModule). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENCE.txt](../../config/part_details/oomp_project_github_mick_mad_hi_fi_audio_codec_module_hi_fi_audio_codec_module_current/original/upstream/1-LICENCE.txt) · [2-README.md](../../config/part_details/oomp_project_github_mick_mad_hi_fi_audio_codec_module_hi_fi_audio_codec_module_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The AK4558EN connects serial audio and a control bus to a stereo analogue header.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Distinguish digital GND from GNDA and check the address straps and external reference clock. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
