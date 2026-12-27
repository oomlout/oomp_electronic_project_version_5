# projects/teensy-based/eagle/teensy-pedal-example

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

OOMP matched **2 of 23 eligible references (8.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C2 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C3 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C4 | 10uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C5 | 1uf | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| IC1 | LM358 | DIP08 | No supported OOMP component family could be inferred. |
| R1 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 22k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | 100K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R6 | 100K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R7 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R8 | 22k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| RV1 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV4 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| RV5 | 10k | POT_ALPHA_RV16AF-20 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | lm7805 | TO-220-ALT | No supported OOMP component family could be inferred. |
| U$1 | TEENSY-PLACEHOLDER | NOTHING | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Proto_Pedal)


<!-- catalogue-blocks:start -->
## Functional blocks

J1 couples through C2 to the VREF-biased follower. IC1A receives AUDIO-OUT and drives J2 through C5. U$1 maps wipers to A1, A7, A6, A3 and A2 and uses the left line contacts. All five potentiometers lie beyond the original Eagle dimension rectangle.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 71 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. The Teensy placeholder is also outside. Verify intended placement before reuse. Verify the enclosure outline before using these placements.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B1) | Audio input | Feeds the audio path through coupling capacitor C2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | Audio output | Takes the output through coupling capacitor C5. |
<!-- catalogue-blocks:end -->
