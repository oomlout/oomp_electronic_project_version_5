# Hardware/Display/KiCad/SparkFun RTK Facet - Display SD

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## Component matching

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 39 footprints. The last render placed 14 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0805_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | `electronic_capacitor_0805_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6, C7 | 3 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | `electronic_capacitor_0603_4_7_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C16 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_1206_bottom_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J2 | 1 | `electronic_connector_micro_sd_push_push_micro_sd_external_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_4_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0603_390000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4 | 3 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x12_FPC_0.5mm | SparkFun-Connector:FPC_0.5mm-12 | Component family was inferred, but package size was not. |
| J4 | Conn_01x06_FPC_1.0mm | SparkFun-Connector:FPC_1.0mm-6_LIF | Component family was inferred, but package size was not. |
| SW1 | SMD_5.2x5.2mm_h2.5mm | SparkFun-Switch:Push_SMD_5.2x5.2mm_h2.5mm | No supported OOMP component family could be inferred. |
| U1 | OLED_0.66" | SparkFun-Display:OLED_0.66-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_RTK_Facet)
