# Hardware/SparkFun_Photon_Wearable_Shield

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

OOMP matched **24 of 50 eligible references (48.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23, JP24 | 24 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J2 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J3 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J4 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J5 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J6 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J7 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J8 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J9 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J10 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J11 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J12 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J13 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J14 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J15 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J16 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J17 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J18 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J19 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J20 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J21 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J22 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J23 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| J24 | PAD | PAD-LONG-2-SIDED | No supported OOMP component family could be inferred. |
| JP25 | M12SMD_COMBINED | 1X12_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP26 | M12SMD_COMBINED | 1X12_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_Wearable_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

The Photon rows fan out to individual pads. Keep separate TX and RX contacts and distinguish VBAT from VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

50 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP25](oomp_normalized/presentation/functional_blocks.html#B1) | Analog and serial row | A0 to A5, DAC, RX, TX and WKP share the row with VIN and ground. |
| [JP26](oomp_normalized/presentation/functional_blocks.html#B2) | Digital and battery row | D0 to D7 accompany reset, VBAT, 3V3 and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Photon VIN | VIN reaches one host contact and the matching outer pad. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B28) | Photon A2 | A2 reaches one host contact and the matching outer pad. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B29) | Photon A1 | A1 reaches one host contact and the matching outer pad. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B30) | Photon A0 | A0 reaches one host contact and the matching outer pad. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B31) | Photon 3V3 | 3V3 reaches one host contact and the matching outer pad. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B32) | Photon RST | RST reaches one host contact and the matching outer pad. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B33) | Photon VBAT | VBAT reaches one host contact and the matching outer pad. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B34) | Photon GND | GND reaches one host contact and the matching outer pad. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B35) | Photon D7 | D7 reaches one host contact and the matching outer pad. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B36) | Photon D6 | D6 reaches one host contact and the matching outer pad. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B37) | Photon D5 | D5 reaches one host contact and the matching outer pad. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B38) | Photon GND | GND reaches one host contact and the matching outer pad. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B39) | Photon D4 | D4 reaches one host contact and the matching outer pad. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B40) | Photon D3 | D3 reaches one host contact and the matching outer pad. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B41) | Photon D2 | D2 reaches one host contact and the matching outer pad. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B42) | Photon D1 | D1 reaches one host contact and the matching outer pad. |
| [JP24](oomp_normalized/presentation/functional_blocks.html#B43) | Photon D0 | D0 reaches one host contact and the matching outer pad. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B44) | Photon TX | TX reaches one host contact and the matching outer pad. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B45) | Photon RX | RX reaches one host contact and the matching outer pad. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B46) | Photon WKP | WKP reaches one host contact and the matching outer pad. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B47) | Photon DAC | DAC reaches one host contact and the matching outer pad. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B48) | Photon A5 | A5 reaches one host contact and the matching outer pad. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B49) | Photon A4 | A4 reaches one host contact and the matching outer pad. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B50) | Photon A3 | A3 reaches one host contact and the matching outer pad. |
<!-- catalogue-blocks:end -->
