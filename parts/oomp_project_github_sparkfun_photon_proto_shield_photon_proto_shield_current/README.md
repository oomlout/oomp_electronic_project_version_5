# Hardware/Photon_Proto_Shield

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

OOMP matched **9 of 10 eligible references (90.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7, JP8, JP9, JP10 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | SPARK_PHOTONTEMPLATE_WIDE | SPARK_PHOTON_TEMPLATE_WIDE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_Proto_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

Photon D0/D1 share SDA/SCL with JP2. No active device. The remaining prototype rows are unassigned.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 114 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B1) | VCC taps | All assigned contacts share VCC. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | GND taps | All assigned contacts share GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Photon I²C | SCL and SDA reach D1 and D0. Pins 1 and 2 share GND and VCC. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B4) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B5) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B6) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B7) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B9) | Isolated lands | No external signal group on these contacts. Check any added wiring separately. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Photon host | D0/SDA and D1/SCL reach JP2. VCC and GND reach JP3 and JP4. |
<!-- catalogue-blocks:end -->
