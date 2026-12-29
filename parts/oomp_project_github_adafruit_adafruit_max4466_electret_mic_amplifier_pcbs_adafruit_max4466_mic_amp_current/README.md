# Adafruit MAX4466 Mic Amp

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_100_pico_farad`](https://oom.lt/electronic_capacitor_0805_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$11, U$14 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | FERRITE | 0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | FERRITE | 0805 | The component value could not be normalized into an OOMP ID. |
| Q1 | CMA-4544PF-W | ELECTRET_9.7 | Component family was inferred, but package size was not. |
| U1 | MAX4466EXK+T | SC70-5 | No supported OOMP component family could be inferred. |
| VR1 | TC33X-2-104E (100K) | TRIMPOT_BOURNS_TC33X-2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MAX4466-Electret-Mic-Amplifier-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb421) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_max4466_electret_mic_amplifier_pcbs_adafruit_max4466_mic_amp_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [microphone](../../navigation/board_pattern/audio/microphone/README.md) / [example_0004](../board_pattern_audio_microphone/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MAX4466 Mic Amp modules">](oomp_normalized/presentation/module_square.svg)

[Microphone](#circuit-1) | [Amplifier](#circuit-2) | [Microphone output header](#circuit-3) | [Ferrite](#circuit-4)

<a name="circuit-1"></a>
### Microphone · Q1 · CMA-4544PF-W

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microphone · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb421&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0005](../functional_block_audio_microphone/example/example_0005/README.md) | Q1 CMA-4544PF-W (unmatched) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [C1 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) |

<a name="circuit-2"></a>
### Amplifier · U1 · MAX4466EXK+T

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb421&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0014](../functional_block_audio_amplifier/example/example_0014/README.md) | U1 MAX4466EXK+T (unmatched) · [R3 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) · [R4 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) · VR1 TC33X-2-104E (100K) (unmatched) · [R7 22K](https://oom.lt/electronic_resistor_0805_22000_ohm) · [C3 100pF](https://oom.lt/electronic_capacitor_0805_100_pico_farad) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Microphone output header · JP1 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microphone output header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb421&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0537](../functional_block_connector_header/example/example_0537/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-4"></a>
### Ferrite · 2 × FERRITE

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb421&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0036](../functional_block_power_supply_ferrite/example/example_0036/README.md) | FB1 FERRITE (unmatched) |
| [B5 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb421&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0037](../functional_block_power_supply_ferrite/example/example_0037/README.md) | FB2 FERRITE (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 is an electret. FB2 and FB1 separate AVCC and AGND from VCC and GND. R3/R4 bias IN+, VR1 wiper returns to OUT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 37 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Microphone output | Pin 3 reaches MAX4466 OUT and VR1. VCC and GND reach the analog rails through FB2 and FB1. |
<!-- catalogue-blocks:end -->
