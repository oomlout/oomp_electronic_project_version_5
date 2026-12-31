# Adafruit MAX98357 Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **9 of 12 eligible references (75.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 18 footprints. The last render placed 6 component models. Check model coverage for U1, FB1, X1, FB2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0805_220_pico_farad`](https://oom.lt/electronic_capacitor_0805_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t`](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U$9, U$10 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| X1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **45 DRC violations** (4 errors and 41 warnings) and **12 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX98357-I2S-Amp-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0021](../board_pattern_audio/example/example_0021/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MAX98357 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0012/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0329/README.md) |

[Amplifier](#circuit-1) | [Output filter](#circuit-2) | [I²S header](#circuit-3) | [Terminal](#circuit-4)

<a name="circuit-1"></a>
### Amplifier · U1 · MAX98357A

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0012](../functional_block_audio_amplifier/example/example_0012/README.md)<br>↳ Local bypass · C1 0.1uF · VDD to GND<br>↳ Local bypass · C2 10uF · VDD to GND | [U1 MAX98357A](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R1 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) |

<a name="circuit-2"></a>
### Output filter · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output filter · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0009](../functional_block_audio_output_filter/example/example_0009/README.md) | FB1 Ferrite (unmatched) · FB2 Ferrite (unmatched) · [C5 220pF](https://oom.lt/electronic_capacitor_0805_220_pico_farad) · [C4 220pF](https://oom.lt/electronic_capacitor_0805_220_pico_farad) |

<a name="circuit-3"></a>
### I²S header · JP1 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²S header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0457](../functional_block_connector_header/example/example_0457/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2s](../../navigation/functional_block/connector/i2s/README.md) / [header](../../navigation/functional_block/connector/i2s/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | [JP1 HEADER-1X7THICKER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-4"></a>
### Terminal · X1 · TERMBLOCK_1X2

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Terminal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0053](../functional_block_connector_terminal/example/example_0053/README.md) | X1 TERMBLOCK_1X2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MAX98357A uses a fixed 1M SD_MODE pull and paired output filters. X1 carries VO- before VO+, unlike the direct J1 order on 56df63.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | I²S speaker driver | BCLK, LRCLK and DIN reach U1. SD_MODE has a 1M pull to VDD. GAIN reaches U1 directly. |
<!-- catalogue-blocks:end -->
