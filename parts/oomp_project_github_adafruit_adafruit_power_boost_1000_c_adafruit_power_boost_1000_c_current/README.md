# Adafruit PowerBoost 1000C Rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 39 eligible references (59.0%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 47 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7, C8 | 3 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | `electronic_capacitor_0805_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | `electronic_capacitor_0805_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHRG/LBO0 | 1 | `electronic_led_0805` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| DONE0 | 1 | `electronic_led_0805_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | `electronic_led_0805_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R4, R13 | 2 | `electronic_resistor_0805_200000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R8, R14, R16, R20 | 5 | `electronic_resistor_0805_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | `electronic_resistor_0805_270000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R17 | 2 | `electronic_resistor_0805_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | `electronic_resistor_0805_75000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$10, U$11 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | JST 2-PH | JSTPH2 | No supported OOMP component family could be inferred. |
| C6 | 100uF | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| CN1 | USBA_FEMALE | USB_HOST-PTH | Component family was inferred, but package size was not. |
| CN4 | MicroUSB | 4UCONN_20329 | Component family was inferred, but package size was not. |
| L1 | 6.8uH | INDUCTOR_5X5MM_TDK_VLC5045 | Component family was inferred, but package size was not. |
| R1 | 1.87M | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 340K | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 1.87M | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 43K | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 49.9K | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 49.9K 1% | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| T1 | MMUN2133LT1G | SC59-BEC | No supported OOMP component family could be inferred. |
| THERM0 | 15K | 0805-NO | No supported OOMP component family could be inferred. |
| U1 | TPS61090RSAR | PVQFN-16 | No supported OOMP component family could be inferred. |
| U2 | MCP73871 | QFN20_4MM | No supported OOMP component family could be inferred. |
| X1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **182 DRC violations** (33 errors and 149 warnings) and **64 unconnected items**. 20 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PowerBoost-1000C)
