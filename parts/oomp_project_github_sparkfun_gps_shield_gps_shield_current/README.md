# Hardware/GPS_Shield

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

OOMP matched **28 of 36 eligible references (77.8%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP4, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP14 | 11 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP13, JP21 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP15 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP16, JP17 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 12mm | BATTCON_12MM | No supported OOMP component family could be inferred. |
| J1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD_ICSP_NOLABELS | No supported OOMP component family could be inferred. |
| J2 | USD_CONNECTOR | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S2 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | APK2112-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | GP3906-TLP | GP3906-TLP | No supported OOMP component family could be inferred. |
| U3 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GPS_Shield)


<!-- catalogue-blocks:start -->
## Functional blocks

S2 selects serial paths. SJ7/8/10 select SPI sources. Check SJ3 for IOREF and SJ11 for battery coupling.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

41 blocks · 285 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B18) | Arduino GPS serial | HW_RX and HW_TX share the rows with D8_SW_RX and D9_SW_TX for serial routing. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B19) | Control contacts | CD reaches the card detect contact. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B20) | Control contacts | HV_CS reaches SJ6 and U3. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B21) | Switched serial | The two S2 contacts run through SJ4/5 to D8_SW_RX and D9_SW_TX. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | IOREF, RESET, 5V and 3.3VIN reach J1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Serial access | HW_RX and HW_TX share host digital lines and reach S2. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B25) | GPS interface | GPS_RX/TX, FIX, reset and PPS reach U2. V_BATT reaches the backup branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Selectable rail | All ten contacts share the SJ1 selected rail. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Ground access | Shared contacts on GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B28) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B29) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B30) | Host digital row | D8/D9 are switched serial. D10–13 can feed SPI through the card links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B33) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B34) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B35) | Unassigned lands | No signal assigned to these contacts in the source. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B36) | Unassigned lands | No signal assigned to these contacts in the source. |
<!-- catalogue-blocks:end -->
