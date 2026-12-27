# Hardware/SparkFun_ProtoShield_Kit_rev40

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

OOMP matched **15 of 25 eligible references (60.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 108 other references. The PCB contains 117 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| GND0, JP_2, JP_3, JP_4, UNK5V0 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| GND_RAIL_1, UNK5V_RAIL0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| GND_RAIL_2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP7, JP10 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11, JP12 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| VDD_RAIL0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BB1 | BREADBOARDMINI | BREADBOARD-MINI | No supported OOMP component family could be inferred. |
| ICSP0 | ICSP | 2X3 | No supported OOMP component family could be inferred. |
| JP8 | ARDUINO_R3_SHIELDR3_PROTO_SHIELD | UNO_R3_PROTO_SHIELD | No supported OOMP component family could be inferred. |
| L1 | LED3MM | LED_3MM | Component family was inferred, but package size was not. |
| L2 | LED3MM | LED_3MM | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S4 | MOMENTARY-SWITCH-SPST-PTH-6.0MM | TACTILE_SWITCH_PTH_6.0MM | No supported OOMP component family could be inferred. |
| SW2 | MOMENTARY-SWITCH-SPST-PTH-6.0MM | TACTILE_SWITCH_PTH_6.0MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Arduino_ProtoShield_Bare_PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

Preserve the reserved JP8 NC pad and the separate 5V and VDD strips. JP3 and JP4 are LED nets.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

98 blocks · 273 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B80) | Arduino prototype I/O | Digital and analog positions share the rows with SCL, SDA, RX, TX and reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B81) | Serial access | RX and TX share supply and ground contacts. Check the NC positions. |
| [GND0](oomp_normalized/presentation/functional_blocks.html#B82) | Ground access | Shared contacts on GND. |
| [JP_2](oomp_normalized/presentation/functional_blocks.html#B83) | Control contacts | D2_NC reaches the R4 bias branch. |
| [JP_3](oomp_normalized/presentation/functional_blocks.html#B84) | LED contacts | The JP3 and JP4 nets reach L1 and L2. |
| [JP_4](oomp_normalized/presentation/functional_blocks.html#B85) | LED contacts | The JP3 and JP4 nets reach L1 and L2. |
| [UNK5V0](oomp_normalized/presentation/functional_blocks.html#B86) | Power rails | Shared contacts on 5V. |
| [GND_RAIL_2](oomp_normalized/presentation/functional_blocks.html#B87) | Ground access | Shared contacts on GND. |
| [VDD_RAIL0](oomp_normalized/presentation/functional_blocks.html#B88) | Common prototyping strip | 4 contacts share one net without a remote component |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B89) | Host breakout | A1, A2 and A5 share the six-pin host row. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B90) | Serial access | RX and TX share supply and ground contacts. Check the NC positions. |
| [GND_RAIL_1](oomp_normalized/presentation/functional_blocks.html#B91) | Ground access | Shared contacts on GND. |
| [UNK5V_RAIL0](oomp_normalized/presentation/functional_blocks.html#B92) | Power rails | Shared contacts on 5V. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B93) | Power and control | VIN, ground, reset and host supplies share this row. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B94) | Serial and GPIO | RX/TX accompany digital contacts D2–7. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B95) | Host bus row | SCL/SDA and D8–13 with AREF and ground. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B98) | Programming lands | Only power and reset have peers. MISO_NC, MOSI_NC and SCK_NC end here. |
<!-- catalogue-blocks:end -->
