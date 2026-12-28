# Hardware/PCM1803A_Breakout-v11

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

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7, C8, C12, C14 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C11, C13 | 5 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | 5V_REG | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V_REG | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | PCM1803SMD | SSOP20 | No supported OOMP component family could be inferred. |
| U4 | 24.576MHz OSCILLATOR | CRYSTAL-SMD-7.5X5.2-6PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/AD_Stereo_Converter-PCM1803A)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0016](../board_pattern_audio/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="PCM1803 A Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0008/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0174/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0260/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0178/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0231/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Linear regulator](#circuit-1) | [Linear regulator](#circuit-2) | [Capacitor](#circuit-3) | [ADC](#circuit-4) | [Oscillator](#circuit-5) | [Strap](#circuit-6) | [I²S header](#circuit-7) | [Header](#circuit-8) | [3.3V rail bypass](#circuit-9)

<a name="circuit-1"></a>
### Linear regulator · U2 · 3.3V_REG

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0062](../functional_block_power_supply_linear_regulator/example/example_0062/README.md) | U2 3.3V_REG (unmatched) |

<a name="circuit-2"></a>
### Linear regulator · U1 · 5V_REG

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0063](../functional_block_power_supply_linear_regulator/example/example_0063/README.md)<br>↳ Input bypass · C1 0.1uF · VCC to GND<br>↳ Input bypass · C2 10uF · VCC to GND<br>↳ Output bypass · C5 10uF · 5V to GND | U1 5V_REG (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-3"></a>
### Capacitor · 2 × 0.1uF · 2 × 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1020](../functional_block_analog_capacitor/example/example_1020/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B4 · Capacitor · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1021](../functional_block_analog_capacitor/example/example_1021/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B5 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1022](../functional_block_analog_capacitor/example/example_1022/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B6 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1023](../functional_block_analog_capacitor/example/example_1023/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### ADC · U3 · PCM1803SMD

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ADC · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [adc](../../navigation/functional_block/audio/adc/README.md) / [example_0001](../functional_block_audio_adc/example/example_0001/README.md)<br>↳ Local bypass · C7 0.1uF · 5V to GND (inferred, 1.48 mm) | U3 PCM1803SMD (unmatched) |
| [B12 · Local bypass for U3 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1060](../functional_block_power_supply_bypass/example/example_1060/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Oscillator · U4 · 24.576MHz OSCILLATOR

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Oscillator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [example_0006](../functional_block_clock_oscillator/example/example_0006/README.md) | U4 24.576MHz OSCILLATOR (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ3 · SOLDERJUMPERTRACE

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0640](../functional_block_configuration_strap/example/example_0640/README.md) | SJ3 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-7"></a>
### I²S header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · I²S header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1774](../functional_block_connector_header/example/example_1774/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2s](../../navigation/functional_block/connector/i2s/README.md) / [header](../../navigation/functional_block/connector/i2s/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | [JP2 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### Header · JP3 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1775](../functional_block_connector_header/example/example_1775/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-9"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1061](../functional_block_power_supply_bypass/example/example_1061/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1062](../functional_block_power_supply_bypass/example/example_1062/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
