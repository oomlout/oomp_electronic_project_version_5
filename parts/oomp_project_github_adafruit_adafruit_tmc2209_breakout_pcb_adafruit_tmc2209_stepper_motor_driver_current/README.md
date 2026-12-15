# Adafruit TMC2209 Stepper Motor Driver

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## Component matching

OOMP matched **18 of 24 eligible references (75.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 52 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | `electronic_capacitor_0603_22_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C6 | 2 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C7, C8 | 4 | `electronic_capacitor_0603_220_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_led_0603_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_10_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0603_20000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_33000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$18, U$22, U$26, U$27 | 4 | `mechanical_mounting_hole_2_2_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 22uF/50V | PANASONIC_C | Component family was inferred, but package size was not. |
| R1 | 0.05Ω/0.25W | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 0.05Ω/0.25W | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 20K Pack | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| VR1 | 10K | RTRIM3314J | No supported OOMP component family could be inferred. |
| X1 | TMC2209_QFN | QFN28_5MM_MICROCHIP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TMC2209-Breakout-PCB)
