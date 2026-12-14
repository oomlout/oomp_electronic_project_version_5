# Adafruit Circuit Playground Express

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 67 eligible references (59.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 97 other references. The PCB contains 81 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C5, C6, C10 | 6 | `electronic_capacitor_0603_1_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C8 | 2 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3, D5 | 2 | `electronic_led_1206` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D6, GND3TAP0, GNDTAP0, GNDTAP2, IO9, IO10, IO12, RX0, SCL0, SDA0, TX0, UNK3.3VTAP0, UNK3V3TAP2, VCC2 | 14 | `mechanical_mounting_hole_3_2_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| F1 | 1 | `electronic_fuse_1206_resettable` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC4 | 1 | `electronic_sensor_accelerometer_lga_16_st_lis3dhtr` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| PWR0 | 1 | `electronic_led_0805_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | `electronic_resistor_0603_47000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R4, R6, R7, R10 | 5 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R9 | 2 | `electronic_resistor_0603_100_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | `electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | 3-6VDC | JSTPH2 | No supported OOMP component family could be inferred. |
| CN1 | MicroB USB | 4UCONN_20329_V2 | Component family was inferred, but package size was not. |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | MIC_PDM | SPK0415HM4H | No supported OOMP component family could be inferred. |
| IC2 | PAM8301 | SOT23-6 | No supported OOMP component family could be inferred. |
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
| Q1 | mmbt2222 | SOT23-R | Component family was inferred, but package size was not. |
| RESET0 | KMR2 | BTN_KMR2_4.6X2.8 | PCB pad count or mounting type conflicts with the inferred part. |
| SP1 | 7.5mm SPK | BUZZER_SMT_7.5MM | No supported OOMP component family could be inferred. |
| SW1 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW2 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SWITCH0 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| THM1 | THERM | _0402 | No supported OOMP component family could be inferred. |
| U1 | VSOP383 | VSOP383 | No supported OOMP component family could be inferred. |
| U2 | ALS-PT19-315C | ALS-PT19-315C | No supported OOMP component family could be inferred. |
| U4 | SPI FLASH | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U$5 | ATSAMD21G18MU | TQFN48_7MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **387 DRC violations** (188 errors and 199 warnings) and **73 unconnected items**. 34 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Circuit-Playground-Express-PCB)
