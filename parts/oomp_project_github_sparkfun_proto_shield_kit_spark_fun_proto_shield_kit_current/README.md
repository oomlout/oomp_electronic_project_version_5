# Hardware/Bare_PCB/Hardware/SparkFun_ProtoShield_Kit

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

OOMP matched **14 of 25 eligible references (56.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JC1, JC2, JC3 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3, JP7, SL7, SL8 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4, SL5, SL6 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BB1 | BREADBOARDMINI | BREADBOARD-MINI | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| ICSP0 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| LED2 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | TAC_SWITCHPTH | TACTILE-PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ProtoShield_Kit)


<!-- catalogue-blocks:start -->
## Functional blocks

Two LEDs and the RES switch have separate taps. ICSP0 exposes programming contacts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 125 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B5) | Serial access | RX and TX share supply and ground contacts. Check the NC positions. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Serial and GPIO | RX/TX accompany digital contacts D2–7. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | D8–13, AREF and ground reach the host rows. |
| [JC1](oomp_normalized/presentation/functional_blocks.html#B8) | Control contacts | RES reaches S2 and R4. |
| [JC2](oomp_normalized/presentation/functional_blocks.html#B9) | LED taps | Each tap reaches one LED branch. |
| [JC3](oomp_normalized/presentation/functional_blocks.html#B10) | LED taps | Each tap reaches one LED branch. |
| [SL7](oomp_normalized/presentation/functional_blocks.html#B11) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [SL8](oomp_normalized/presentation/functional_blocks.html#B12) | Power and control | VIN, ground, reset and host supplies share this row. |
| [SL5](oomp_normalized/presentation/functional_blocks.html#B13) | Serial and GPIO | RX/TX accompany digital contacts D2–7. |
| [SL6](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | D8–13, AREF and ground reach the host rows. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 5V. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Ground access | Shared contacts on GND. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Power and control | VIN, ground, reset and host supplies share this row. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B21) | Programming lands | Only reset and power have peers. MISO, MOSI and SCK end at the programming lands. |
<!-- catalogue-blocks:end -->
