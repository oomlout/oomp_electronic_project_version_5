# Adafruit-FONA-800-GSM-Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 47 eligible references (51.1%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 56 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ADC0, PWM0, VBUS0 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C1, C9, C11 | 3 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHRG0 | 1 | `electronic_led_0805` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3, D4, D5, D6 | 4 | `electronic_diode_switching_sod_323_onsemi_1n4148ws` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| DONE0, PWRSTAT0 | 2 | `electronic_led_0805_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_12_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| NETSTAT0 | 1 | `electronic_led_0805_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | `electronic_resistor_0805_470_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R4, R5 | 3 | `electronic_resistor_0805_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0805_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$33, U$34 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 33pF | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 10pF | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 33pF | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 10pF | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 33pF | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 100uF | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 10pF | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 33pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| C15 | 10pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| C16 | 33pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| C17 | 10pF | RESPACK_4X0603 | Capacitor network requires a verified array identity and topology. |
| CN2 | JSTPH | JSTPH2 | Component family was inferred, but package size was not. |
| D1 | MMSZ5231BT1G | SOD-123 | Component family was inferred, but package size was not. |
| D2 | SMF05C | SOT363 | Component family was inferred, but package size was not. |
| IC1 | 74VHCT125PW | TSSOP14 | No supported OOMP component family could be inferred. |
| Q1 | DTC143ZUAT106 | SC59-BEC | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | SIM800H/L | SIM800L | No supported OOMP component family could be inferred. |
| U2 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | SMACONNECTOR_EDGE_UFL | SMA_EDGELAUNCH_UFL | No supported OOMP component family could be inferred. |
| X2 | MicroB | 4UCONN_20329 | No supported OOMP component family could be inferred. |
| X4 | AUDIO_3.5MMJACK_4POL | 4UCONN_18510 | No supported OOMP component family could be inferred. |
| X6 | SIM_LOCKAMPHENOL | C707_10M006_512_2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **332 DRC violations** (88 errors and 244 warnings) and **103 unconnected items**. 28 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-FONA-800-GSM-Breakout-PCB)
