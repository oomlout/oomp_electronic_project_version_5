# Adafruit BMP585 Temperature and Pressure Sensor rev B

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## Component matching

OOMP matched **16 of 17 eligible references (94.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 40 footprints. The last render placed 12 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4, C5 | 2 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3, CONN4 | 2 | `electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_diode_switching_sod_323_onsemi_1n4148ws` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | `electronic_transistor_sot_363_6_mosfet_n_channel_dual` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R4, R5 | 3 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin` | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U1 | 1 | `electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$40, U$41 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | BMP585 | LGA9_BMP585_BOS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-BMP5xx-Temperature-and-Pressure-Sensor-PCB)
