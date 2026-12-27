# Hardware/SparkFun_Thing_Plus_ESP32_C5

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

OOMP matched **37 of 47 eligible references (78.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 148 other references. The PCB contains 133 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8, C10 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5, C6, C7, C9 | 7 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so`](https://oom.lt/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J2 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J4 | 1 | [`electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit`](https://oom.lt/electronic_connector_micro_sd_friction_fit_micro_sd_friction_fit) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R5, R6, R13, R14 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R11, R12 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2, U4 | 2 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | WS2812B | SparkFun-LED:WS2812_2020 | Component family was inferred, but package size was not. |
| J3 | JST_2mm | SparkFun-Connector:JST_1x02_P2.0mm_Horizontal_SMD | Component family was inferred, but package size was not. |
| JP2 | MEAS | SparkFun-Jumper:Jumper_2_PTH_SMD_Combo-NC | No supported OOMP component family could be inferred. |
| SW1 | SMD_4.6x2.8mm_h2.5mm | SparkFun-Switch:Push_SMD_4.6x2.8mm_h2.5mm | No supported OOMP component family could be inferred. |
| SW2 | SMD_4.6x2.8mm_h2.5mm | SparkFun-Switch:Push_SMD_4.6x2.8mm_h2.5mm | No supported OOMP component family could be inferred. |
| U1 | ESP32-C5-WROOM-1 | SparkFun-RF:ESP32-C5-WROOM-1-NARROW | No supported OOMP component family could be inferred. |
| U3 | ThingPlus | SparkFun-Board:ThingPlus_With_Connectors | No supported OOMP component family could be inferred. |
| U5 | MCP73831 | SparkFun-Semiconductor-Standard:SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | MAX17048 | SparkFun-Semiconductor-Standard:DFN-8_2x2mm_P0.5mm_EP1.2x0.8mm | No supported OOMP component family could be inferred. |
| U7 | LM66200 | SparkFun-Semiconductor-Standard:SOT-583-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Thing_Plus_ESP32-C5)


<!-- catalogue-blocks:start -->
## Functional blocks

IO8 to IO10 share J4. JP10 can join card detect. JP6 and JP7 set the Qwiic supply path. Check JP11 for LED_DO.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

42 blocks · 220 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B34) | Thing Plus I/O | IO23 and IO24 carry SDA and SCL. IO11 and IO12 carry UART. J4 shares PICO, POCI and SCK. Check JP11. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D2](oomp_normalized/presentation/functional_blocks.html#B37)

Input side · JP12.1

Output side · JP11.1
<!-- catalogue-blocks:end -->
