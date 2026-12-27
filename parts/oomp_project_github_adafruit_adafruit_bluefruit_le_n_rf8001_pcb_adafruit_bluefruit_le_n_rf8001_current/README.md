# Adafruit Bluefruit LE nRF8001 v2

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

OOMP matched **21 of 32 eligible references (65.6%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C13, C14 | 4 | [`electronic_capacitor_0805_15_pico_farad`](https://oom.lt/electronic_capacitor_0805_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C10, C12 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_1_8_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_8_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0402_1_2_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_2_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C16, C17 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0805_33_nano_farad`](https://oom.lt/electronic_capacitor_0805_33_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C15 | 1 | [`electronic_capacitor_0402_1_5_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_5_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L4 | 1 | [`electronic_inductor_0603_10_micro_henry`](https://oom.lt/electronic_inductor_0603_10_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | MMZ1608B121C | 0805 | The component value could not be normalized into an OOMP ID. |
| L1 | 8.2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 5.6nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L3 | 3.9nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L5 | 15nH | _0603 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | nRF8001 | QFN32_5MM | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3v | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | 74HC4050D | TSSOP16 | No supported OOMP component family could be inferred. |
| U$28 | ANTENNA_PCBNRF8001_1.6MM | ANT_PCB_2.4GHZ_NRF8001_1.6MM_1OZ | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |
| Y2 | FC-255 32.7680K-A3 | CRYSTAL_8X3.8 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-nRF8001-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers REQN, RESET, MOSI and SCK. RDYN returns directly. L4 and L5 are in the DCC branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | SPI and control | SCK, MOSI, RESET and REQN reach U3. MISO, RDYN and ACTIVE reach U1 directly. |
<!-- catalogue-blocks:end -->
