# Adafruit ItsyBitsy RP2040

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 36 eligible references (72.2%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 49 other references. The PCB contains 41 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C11 | 2 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C10, C12, C13, C16 | 6 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C8 | 2 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19, C20 | 2 | `electronic_capacitor_0402_22_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC3 | 1 | `electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_5_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP4 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_14_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R5 | 3 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | `electronic_resistor_0402_22_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7, R11 | 3 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | NSR0320 | SOD-323F | Component family was inferred, but package size was not. |
| D2 | NSR0320 | SOD-323F | Component family was inferred, but package size was not. |
| D3 | NSR0320 | SOD-323F | Component family was inferred, but package size was not. |
| IC1 | 74HCT1G125DBV | SC70-5 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| SW2 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW3 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | GD25x16 | USON8_4X4 | No supported OOMP component family could be inferred. |
| X3 | microUSB | 4UCONN_20329_NARROW | No supported OOMP component family could be inferred. |
| Y1 | 12MHZ | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **355 DRC violations** (209 errors and 146 warnings) and **36 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ItsyBitsy-RP2040-PCB)
