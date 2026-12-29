# Adafruit STEMMA Audio Amp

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

OOMP matched **17 of 21 eligible references (81.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C7 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_220_pico_farad`](https://oom.lt/electronic_capacitor_0603_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1, FB2 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_30000_ohm`](https://oom.lt/electronic_resistor_0603_30000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R4 | 10K Trim | RTRIM3314J | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | PAM8302 | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X4 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-STEMMA-Audio-Amp-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_audio_amp_pcb_adafruit_stemma_audio_amp_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0005](../board_pattern_audio_amplifier/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit STEMMA Audio Amp modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0141/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0165/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0174/README.md) |

[Amplifier](#circuit-1) | [Output filter](#circuit-2) | [Indicator](#circuit-3) | [Amplifier input header](#circuit-4) | [Power and data · JST PH](#circuit-5) | [Terminal](#circuit-6)

<a name="circuit-1"></a>
### Amplifier · U2 · PAM8302

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0005](../functional_block_audio_amplifier/example/example_0005/README.md)<br>↳ Local bypass · C1 0.1uF · VIN to GND<br>↳ Local bypass · C4 10uF · VIN to GND<br>↳ Local bypass · C7 10uF · VIN to GND | U2 PAM8302 (unmatched) · R4 10K Trim (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R1 30K](https://oom.lt/electronic_resistor_0603_30000_ohm) · [R2 30K](https://oom.lt/electronic_resistor_0603_30000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Output filter · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output filter · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0002](../functional_block_audio_output_filter/example/example_0002/README.md) | [FB1 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [FB2 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [C6 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) · [C5 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |

<a name="circuit-3"></a>
### Indicator · D2 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0021](../functional_block_indicator_status_power/example/example_0021/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-4"></a>
### Amplifier input header · 3 pads · 2.54 mm · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Amplifier input header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0677](../functional_block_connector_header/example/example_0677/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B5 · Audio in and speaker out header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0242](../functional_block_connector_header/example/example_0242/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-5"></a>
### Power and data · JST PH · X4 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data · JST PH · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0029](../functional_block_connector_jst/example/example_0029/README.md)<br>X4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | X4 JST PH 3 (unmatched) |

<a name="circuit-6"></a>
### Terminal · X2 · 3.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0029](../functional_block_connector_terminal/example/example_0029/README.md) | X2 3.5mm (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X4 and JP1 share SIGNAL with JP2. X2 pins 1 and 2 carry VO- and VO+, reversed from 73232b. SD tied to VIN. SJ1 selects indication. Ferrite ratings unconfirmed.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 54 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Amplifier input | SIGNAL reaches R4 and couples via C2 and R1 to IN+. VIN and GND are shared with X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Audio in and speaker out | SIGNAL feeds R4. Pins 4 and 5 carry VO+ and VO- after FB1 and FB2, also on X2 in reverse order. |
<!-- catalogue-blocks:end -->
