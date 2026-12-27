# Hardware/SparkFun_TransmogriShield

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

OOMP matched **0 of 9 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | Female | 2X3_SMD | No supported OOMP component family could be inferred. |
| JP1 | Male | 1X10_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | Female | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | Female | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | Male | 1X06_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP6 | Female | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP7 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP8 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP9 | Female | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/TransmogriShield)


<!-- catalogue-blocks:start -->
## Functional blocks

Male and female rows carry host nets between contact patterns. JP9 exposes the two-wire bus alongside A0–3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 94 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B1) | SPI adapter | Only MISO, MOSI and SCK are assigned on the six lands. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Digital and I2C row | Positions 8 to 10, AREF, ground, SCL and SDA have peers. Positions 11 to 13 end here. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Digital I/O | Contacts 0–7 map across the host rows. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | SPI and GPIO | MISO, MOSI and SCK share the row with pins 8–10. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Power and control | VIN, 5V, 3.3V and reset span the rows. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B6) | Host I²C | SCL/SDA and A0–3 reach the host rows. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Power and control | VIN, 5V, 3.3V and reset span the rows. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | Contacts 0–7 map across the host rows. |
<!-- catalogue-blocks:end -->
