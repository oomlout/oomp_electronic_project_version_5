# Hardware/LuMini_1Inch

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

OOMP matched **0 of 20 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 97 other references. The PCB contains 72 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D2 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D3 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D4 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D5 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D6 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D7 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D8 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D9 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D10 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D11 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D12 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D13 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D14 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D15 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D16 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D17 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D18 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D19 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |
| D20 | APA102-2020 | APA102-2020 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LuMini_1_Inch)


<!-- catalogue-blocks:start -->
## Functional blocks

J2 sends DI and CI to D1. D20 sends DO and CO to J4. J1 supplies 5V and GND. C1 says DNP. Four standoffs are grounded.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 132 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B8) → [D2](oomp_normalized/presentation/functional_blocks.html#B19) → [D3](oomp_normalized/presentation/functional_blocks.html#B21) → [D4](oomp_normalized/presentation/functional_blocks.html#B22) → [D5](oomp_normalized/presentation/functional_blocks.html#B23) → [D6](oomp_normalized/presentation/functional_blocks.html#B24) → [D7](oomp_normalized/presentation/functional_blocks.html#B25) → [D8](oomp_normalized/presentation/functional_blocks.html#B26) → [D9](oomp_normalized/presentation/functional_blocks.html#B27) → [D10](oomp_normalized/presentation/functional_blocks.html#B9) → [D11](oomp_normalized/presentation/functional_blocks.html#B10) → [D12](oomp_normalized/presentation/functional_blocks.html#B11) → [D13](oomp_normalized/presentation/functional_blocks.html#B12) → [D14](oomp_normalized/presentation/functional_blocks.html#B13) → [D15](oomp_normalized/presentation/functional_blocks.html#B14) → [D16](oomp_normalized/presentation/functional_blocks.html#B15) → [D17](oomp_normalized/presentation/functional_blocks.html#B16) → [D18](oomp_normalized/presentation/functional_blocks.html#B17) → [D19](oomp_normalized/presentation/functional_blocks.html#B18) → [D20](oomp_normalized/presentation/functional_blocks.html#B20)

Input side · J2.P$1

Output side · J4.P$1
<!-- catalogue-blocks:end -->
