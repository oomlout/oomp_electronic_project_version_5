# Hardware/SparkFun_RFM22_SHield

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_470_pico_farad`](https://oom.lt/electronic_capacitor_0402_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP5, JP6 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MIC5202-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | RFM22 | RFM22-XXX-S2 | No supported OOMP component family could be inferred. |
| U3 | 74HC4050 LVL CONVERTER | SO016 | No supported OOMP component family could be inferred. |
| U4 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD_NOHOLES | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RFM22_Shield-434MHz)


<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers radio inputs. Check SJ1–4 for select, shutdown, GPIO and interrupt routing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U4](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino radio interface | 3V-MISO, 5V-MOSI and 5V-SCK serve the radio alongside ARST, VCC and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Antenna feed | ANT reaches U2 directly. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Control contacts | 5V-NSEL reaches a selectable radio branch. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Control contacts | SDN reaches a selectable radio branch. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B14) | Control contacts | 3V-GPIO2 reaches a selectable radio branch. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 3.3V. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Control contacts | 3V-NIRQ reaches a selectable radio branch. |
<!-- catalogue-blocks:end -->
