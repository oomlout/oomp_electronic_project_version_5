# Adafruit NeoTrellis 4x4

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **33 of 60 eligible references (55.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 89 other references. The PCB contains 118 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C8 | 5 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13, D14, D15, D16 | 16 | `electronic_diode_switching_sod_323_onsemi_1n4148ws` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q1, Q2 | 2 | `electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R6, R7, R8 | 6 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2 | 2 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | ATSAMD09D14A-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| IC3 | 741G125DBVAHCT | SOT23-5 | No supported OOMP component family could be inferred. |
| JP1 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| JP2 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| JP3 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| JP4 | HEADER-1X5EDGESMT | 5P_EDGECONNECT | Component family was inferred, but package size was not. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED2 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED3 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED4 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED5 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED6 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED7 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED8 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED9 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED10 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED11 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED12 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED13 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED14 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED15 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| LED16 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| TP1 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP2 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP3 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP4 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| X2 | STEMMA_I2C_RASMT | JSTPH4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **643 DRC violations** (260 errors and 383 warnings) and **70 unconnected items**. 28 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoTrellis-4x4-PCB)
