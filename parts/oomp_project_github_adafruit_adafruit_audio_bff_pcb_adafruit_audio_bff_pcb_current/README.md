# Adafruit Audio BFF PCB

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

OOMP matched **9 of 14 eligible references (64.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0402_220_pico_farad`](https://oom.lt/electronic_capacitor_0402_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | Ferrite | _0402 | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | _0402 | The component value could not be normalized into an OOMP ID. |
| U1 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |
| U$12 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| X1 | MicroSD | MOLEX_104031-0811 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Audio-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_audio_bff_pcb_adafruit_audio_bff_pcb_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [adafruit](../../navigation/board_pattern/audio/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Audio BFF PCB modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Memory](#memory-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Speaker filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_96af0a](../../navigation/functional_block/audio/output_filter/adafruit/adaf_96af0a/README.md) | FB1 Ferrite (unmatched) · FB2 Ferrite (unmatched) · [C6 220pF](https://oom.lt/electronic_capacitor_0402_220_pico_farad) · [C5 220pF](https://oom.lt/electronic_capacitor_0402_220_pico_farad) |
| [B2 · MAX98357A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_96af0a](../../navigation/functional_block/audio/amplifier/adafruit/adaf_96af0a/README.md) | U1 MAX98357A (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R2 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) · SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · microSD socket](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_96af0a](../../navigation/functional_block/memory/removable/adafruit/adaf_96af0a/README.md) | X1 MicroSD (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_96af0a](../../navigation/functional_block/connector/audio/adafruit/adaf_96af0a/README.md) | U$12 CON_MOLEX_2P (unmatched) |
| [B5 · Castellated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_96af0a](../../navigation/functional_block/connector/castellated/adafruit/adaf_96af0a/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |
| [B6 · Castellated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [adafruit](../../navigation/functional_block/connector/castellated/adafruit/README.md) / [adaf_96af0a_b6](../../navigation/functional_block/connector/castellated/adafruit/adaf_96af0a_b6/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries SD_CS and I²S. JP3 carries card MISO, MOSI and SCK. X1 uses 3.3V. SJ1 selects GAIN. Amplifier uses +5V. Link states and ferrite ratings unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 80 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
