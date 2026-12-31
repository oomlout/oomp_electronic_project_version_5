# Adafruit MAX98357 Breakout - Stereo rev B

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_stereo_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_stereo_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 25 eligible references (88.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 51 footprints. The last render placed 15 component models. Check model coverage for R2, LEFTSPK0, RIGHTSPK0, R4, LEFTAMP0, RIGHTAMP0. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5, C7, C8 | 4 | [`electronic_capacitor_0603_220_pico_farad`](https://oom.lt/electronic_capacitor_0603_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| FB1, FB2, FB3, FB4 | 4 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LEFTAMP0, RIGHTAMP0 | 2 | [`electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t`](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| R1, R3 | 2 | [`electronic_resistor_0603_49900_ohm`](https://oom.lt/electronic_resistor_0603_49900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_487000_ohm`](https://oom.lt/electronic_resistor_0603_487000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| U$9, U$10, U$23, U$24 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LEFTSPK0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| R2 | 370K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| RIGHTSPK0 | 3.5mm | TERMBLOCK_1X2-3.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **124 DRC violations** (36 errors and 88 warnings) and **20 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX98357-I2S-Amp-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_stereo_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0017](../board_pattern_audio/example/example_0017/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MAX98357 Breakout Stereo modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0009/README.md) |

[Mode](#circuit-1) | [Output filter](#circuit-2) | [Amplifier](#circuit-3) | [I²S header](#circuit-4) | [Terminal](#circuit-5) | [VDD rail bypass](#circuit-6)

<a name="circuit-1"></a>
### Mode · SOLDERJUMPER_2WAY · 370K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mode · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0012](../functional_block_configuration_mode/example/example_0012/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) · [R1 49.9K](https://oom.lt/electronic_resistor_0603_49900_ohm) · [R3 49.9K](https://oom.lt/electronic_resistor_0603_49900_ohm) |
| [B2 · Mode · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0013](../functional_block_configuration_mode/example/example_0013/README.md) | R2 370K (unmatched) · [R4 487K](https://oom.lt/electronic_resistor_0603_487000_ohm) · UNK3V0 SOLDERJUMPER (unmatched) |

<a name="circuit-2"></a>
### Output filter · 2 × Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Output filter · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0007](../functional_block_audio_output_filter/example/example_0007/README.md) | [FB1 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [FB2 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [C5 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) · [C4 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |
| [B4 · Output filter · FB3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0008](../functional_block_audio_output_filter/example/example_0008/README.md) | [FB3 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [FB4 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [C8 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) · [C7 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |

<a name="circuit-3"></a>
### Amplifier · 2 × MAX98357A

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Amplifier · LEFTAMP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0009](../functional_block_audio_amplifier/example/example_0009/README.md) | [LEFTAMP0 MAX98357A](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) |
| [B6 · Amplifier · RIGHTAMP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0010](../functional_block_audio_amplifier/example/example_0010/README.md) | [RIGHTAMP0 MAX98357A](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) |

<a name="circuit-4"></a>
### I²S header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I²S header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0411](../functional_block_connector_header/example/example_0411/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2s](../../navigation/functional_block/connector/i2s/README.md) / [header](../../navigation/functional_block/connector/i2s/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | [JP2 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-5"></a>
### Terminal · 2 × 3.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Terminal · LEFTSPK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0049](../functional_block_connector_terminal/example/example_0049/README.md) | LEFTSPK0 3.5mm (unmatched) |
| [B9 · Terminal · RIGHTSPK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0050](../functional_block_connector_terminal/example/example_0050/README.md) | RIGHTSPK0 3.5mm (unmatched) |

<a name="circuit-6"></a>
### VDD rail bypass · 2 × 0.1uF · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · VDD rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0374](../functional_block_power_supply_bypass/example/example_0374/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · VDD rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0374](../functional_block_power_supply_bypass/example/example_0374/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · VDD rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0243](../functional_block_power_supply_bypass/example/example_0243/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · VDD rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b8b8d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0243](../functional_block_power_supply_bypass/example/example_0243/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Left SD_MODE tied to VDD. Right SD uses R2 plus optional R4 via 3V alias UNK3V0. Separate outputs each ordered minus then plus. Link states and ferrite ratings unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 73 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Stereo I²S and gain | BCLK, LRCLK and DIN reach both MAX98357A devices. GAIN shares SJ1. SD_MODE wiring differs by channel. |
<!-- catalogue-blocks:end -->
