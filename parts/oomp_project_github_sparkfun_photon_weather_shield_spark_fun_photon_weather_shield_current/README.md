# Hardware/SparkFun_Photon_Weather_Shield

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

OOMP matched **20 of 36 eligible references (55.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R17 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12, R13, R14, R15, R16 | 6 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C13 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D5 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D7 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D8 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D9 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| JP5-DNP0 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| JP6-DNP0 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP7 | RJ11 | RJ11-6 | No supported OOMP component family could be inferred. |
| JP8 | RJ11 | RJ11-6 | No supported OOMP component family could be inferred. |
| JP9 | PHOTON_TEMPLATE_WIDE_LOCKING | SPARK_PHOTON_TEMPLATE_WIDE_LOCKING | No supported OOMP component family could be inferred. |
| U1 | 3.3V MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | HTU21D | HTU21D | No supported OOMP component family could be inferred. |
| U3 | MPL3115A2LGA8 | LGA8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_Weather_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

JP5-DNP0 and JP6-DNP0 are optional supplies. SJ2 selects input. RAIN, WDIR and WSPEED each have paired clamps. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 153 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | SCL/SDA share both sensors. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RXI and TXO reach the Photon. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Moisture input | SOIL_MOIST and SOIL_MOIST_POWER share a ground contact. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | SOIL_TEMP has a 3.3V pull-up via R1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B23) | Photon weather sensors | SCL, SDA, RXI and TXO accompany rain, wind and soil sensor signals. |
<!-- catalogue-blocks:end -->
