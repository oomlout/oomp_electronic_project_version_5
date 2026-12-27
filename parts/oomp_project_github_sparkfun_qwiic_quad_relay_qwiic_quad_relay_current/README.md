# Hardware/Qwiic_Quad_Relay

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

OOMP matched **35 of 60 eligible references (58.3%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 98 other references. The PCB contains 129 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D4, D7, D9 | 4 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D11 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D12 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP1, JP4, JP5, JP6, JP7 | 5 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R7, R9, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R8, R10 | 4 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_12000_ohm`](https://oom.lt/electronic_resistor_0603_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14, R15 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D3 | 1A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| D5 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D8 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J4 | POWER_JACK | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| J5 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| J6 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| J7 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| J8 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| K1 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| K2 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| K3 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| K4 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| L1 | 15uH | INDUCTOR_15UH | Component family was inferred, but package size was not. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | LMR14010A | SOT23-6 | No supported OOMP component family could be inferred. |
| U2 | DUAL-OPTOISOLATOR_SOIC8 | SO08 | No supported OOMP component family could be inferred. |
| U3 | DUAL-OPTOISOLATOR_SOIC8 | SO08 | No supported OOMP component family could be inferred. |
| U4 | ATTINY84-ARDUINO | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Quad_Relay)


<!-- catalogue-blocks:start -->
## Functional blocks

Control and coil returns share ground. U2 takes controls 1 and 2 to OPTO_3 and OPTO_4. U3 takes controls 3 and 4 to OPTO_1 and OPTO_2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | Qwiic bus | No-pop row. SDA/MOSI and SCL/SCK share J2, J3 and the J9 programming pads. 3.3V and ground accompany the bus. |
<!-- catalogue-blocks:end -->
