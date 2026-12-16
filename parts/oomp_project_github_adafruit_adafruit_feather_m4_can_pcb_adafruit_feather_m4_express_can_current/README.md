# Adafruit Feather M4 Express CAN

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| ![KiCad populated view](oomp_normalized/presentation/images/pcb_3d_populated.png) | ![Isometric view](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **31 of 49 eligible references (63.3%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 68 other references. The PCB contains 63 footprints. The last render placed 29 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4 | 2 | `electronic_capacitor_0603_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8, C13, C16, C17 | 7 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C10, C11, C12, C14, C15 | 6 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C18 | 1 | `electronic_capacitor_0805_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | `electronic_led_0603` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_16_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R5, R6, R7 | 6 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R12, R13 | 3 | `electronic_resistor_0603_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | MBR540 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | TCAN1051HGV | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| IC3 | AP3602 | SOT23-6 | No supported OOMP component family could be inferred. |
| L2 | 10uH | INDUCTOR_1007 | Component family was inferred, but package size was not. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| Q3 | DMG341 | SOT23-R | Component family was inferred, but package size was not. |
| R9 | 100K | RESPACK_4X0603_NO | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R10 | 60 ohm | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 60 ohm | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | 2MB Flash | USON8 | No supported OOMP component family could be inferred. |
| U2 | AP2112-3.3 | SOT23-5@1 | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U$14 | ATSAMD51J | PQFN64-1 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X2 | 32.768 | XTAL3215 | No supported OOMP component family could be inferred. |
| X4 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X6 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **428 DRC violations** (196 errors and 232 warnings) and **62 unconnected items**. 22 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-M4-CAN-PCB)
