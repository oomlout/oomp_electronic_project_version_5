# AudioAmpUNIT

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **8 of 13 eligible references (61.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_56000_ohm`](https://oom.lt/electronic_resistor_0603_56000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_30000_ohm`](https://oom.lt/electronic_resistor_0603_30000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100u | Capacitor_SMD:C_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| CN1 | CON_GROVE | akita:CON_GROVE_H | Component family was inferred, but package size was not. |
| J1 | AudioJack2_Ground_Switch | akita:CON_AJ-1780 | No supported OOMP component family could be inferred. |
| J2 | Conn_01x02 | akita:CON_HT396R_2P | Component family was inferred, but package size was not. |
| U1 | AMP_HT8693 | akita:SOP-8-EP_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/akita11/AudioAmpUnit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0011](../board_pattern_audio_amplifier/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="AudioAmpUNIT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0841/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0938/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0931/README.md) |

[HT8693 amplifier](#circuit-1) | [Grove connection](#circuit-2) | [Speaker outputs](#circuit-3) | [Supply indicator](#circuit-4)

<a name="circuit-1"></a>
### HT8693 amplifier · U1 · AMP_HT8693

| Circuit and taxonomy | Components |
|---|---|
| [B1 · HT8693 amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0058](../functional_block_audio_amplifier/example/example_0058/README.md)<br>↳ Local bypass · C1 100u · +5V to GND<br>↳ Local bypass · C2 0.1u · +5V to GND | U1 AMP_HT8693 (unmatched) · C1 100u (unmatched) · [C2 0.1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1u](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R2 56k](https://oom.lt/electronic_resistor_0603_56000_ohm) · [R3 56k](https://oom.lt/electronic_resistor_0603_56000_ohm) · [R4 30k](https://oom.lt/electronic_resistor_0603_30000_ohm) · JP1 SolderJumper_3_Bridged12 (unmatched) |

<a name="circuit-2"></a>
### Grove connection · CN1 · 4 pads · 2 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Grove connection · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0003](../functional_block_connector_header_power_data/example/example_0003/README.md)<br>CN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/header/2_mm/README.md) | CN1 CON_GROVE (unmatched) · JP3 SolderJumper_3_Bridged12 (unmatched) · JP4 SolderJumper_3_Bridged12 (unmatched) |

<a name="circuit-3"></a>
### Speaker outputs · J1 · AudioJack2_Ground_Switch

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Speaker outputs · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0055](../functional_block_connector_audio/example/example_0055/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | J1 AudioJack2_Ground_Switch (unmatched) · J2 Conn_01x02 (unmatched) |

<a name="circuit-4"></a>
### Supply indicator · D1 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0388](../functional_block_indicator_status_power/example/example_0388/README.md) | [D1 LED](https://oom.lt/electronic_led_0603) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Circuit diagrams

[HT8693 amplifier](oomp_normalized/presentation/modules/B1.svg) · [Grove connection](oomp_normalized/presentation/modules/B2.svg) · [Speaker outputs](oomp_normalized/presentation/modules/B3.svg) · [Supply indicator](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg)

[Source at 919430ef16](https://github.com/akita11/AudioAmpUnit/tree/919430ef166815d31e52859d0c345c8ebe8fd5b3) · [Source manifest](../../config/part_details/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 8 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [akita11/AudioAmpUnit](https://github.com/akita11/AudioAmpUnit). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The HT8693 is a single amplifier with two physical output choices.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 47 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify jumper positions and the return contact at the audio jack. The return is shared with J2 and is not labelled ground.
<!-- catalogue-blocks:end -->
