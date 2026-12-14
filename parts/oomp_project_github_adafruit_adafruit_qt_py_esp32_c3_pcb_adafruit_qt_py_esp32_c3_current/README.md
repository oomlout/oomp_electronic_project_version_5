# Adafruit QT Py ESP32-C3

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **21 of 39 eligible references (53.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 46 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C8 | 3 | `electronic_capacitor_0805_22_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C11, C15 | 4 | `electronic_capacitor_0402_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C10, C14 | 3 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C16 | 1 | `electronic_capacitor_0402_10_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_7_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0402_0_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | `electronic_resistor_0402_5100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | TBD | _0402NO | The component value could not be normalized into an OOMP ID. |
| C9 | TBD | _0402NO | The component value could not be normalized into an OOMP ID. |
| C17 | 16pF | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| C18 | 16pF | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| CONN1 | STEMMA_I2C_QTSKINNY | JST_SH4_SKINNY | Component family was inferred, but package size was not. |
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| D2 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| GND0 | TESTPOINT_MINUS | TESTPOINT_MINUS_1X3MM | No supported OOMP component family could be inferred. |
| L1 | 2nH | _0402 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 0 ohm | _0402 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| Q1 | BOOT0 | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| Q2 | reset | BTN_KMR2_SLIM | Component family was inferred, but package size was not. |
| U2 | ESP32-C3FH4 | QFN32_5MM | No supported OOMP component family could be inferred. |
| VBAT0 | TESTPOINT_PLUS13 | TESTPOINT_PLUS_1X3MM | No supported OOMP component family could be inferred. |
| X1 | 2.4GHz | ANT_2450AT18B100 | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| Y1 | 40MHz | CRYSTAL_2X1.6 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **554 DRC violations** (368 errors and 186 warnings) and **35 unconnected items**. 21 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB)
