# Adafruit Speaker Bonnet rev D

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

OOMP matched **12 of 22 eligible references (54.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C9, C10 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4, JP5 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_220000_ohm`](https://oom.lt/electronic_resistor_0805_220000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB4 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| LEFT0 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |
| RIGHT0 | MAX98357A | QFN16_3MM | PCB pad count or mounting type conflicts with the inferred part. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| X1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X3 | 4 JST-PH | JSTPH4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Stereo-Speaker-Bonnet-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

SJ2 selects SD from GPIO4 or 3.3V. R1 links SD to SD_MODE. All four output capacitors are DNP. SJ1 selects gain.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 186 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B7) | Audio and host | BCLK, LRCLK and DIN share both amplifiers. SPI, RXD, TXD, SCL and SDA pass from RPI1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | 5.0V taps | All assigned contacts share 5.0V. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | 3.3V taps | All assigned contacts share 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B10) | GND taps | All assigned contacts share GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B11) | Pi interface | BCLK, LRCLK and DIN feed both amplifiers. SPI, UART and I²C also reach CONN1. |
<!-- catalogue-blocks:end -->
