# pcb/ratt

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_monochron_monochron_ratt_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_monochron_monochron_ratt_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 36 eligible references (11.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 33 footprints. The last render placed 3 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_14_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SP1 | 1 | `mechanical_mounting_hole_1_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | CR1220 | CR1220-THM | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 10uF/25V | E2,5-6E | Component family was inferred, but package size was not. |
| C3 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C4 | 100/6VuF | E2,5-6E | Component family was inferred, but package size was not. |
| C5 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| D1 | 1N4004 | DO41-10 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA168-20P | DIL28-3 | No supported OOMP component family could be inferred. |
| IC2 | 78L05Z | TO92 | No supported OOMP component family could be inferred. |
| IC2'0 | 7805T | TO220H | No supported OOMP component family could be inferred. |
| IC3 | DS1307 | DIL08 | No supported OOMP component family could be inferred. |
| ISP0 | ISP | 2X03 | No supported OOMP component family could be inferred. |
| J1 | 2.1MMJACK | PJ-102A | No supported OOMP component family could be inferred. |
| LED1 | Red | LED3MM | Component family was inferred, but package size was not. |
| Q1 | 32.768 | TC38H | Component family was inferred, but package size was not. |
| R1 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 100 | 0207_10 | Component family was inferred, but package size was not. |
| R2'0 | 100 | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R4 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R5 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R6 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R7 | 1K | 0207_10 | Component family was inferred, but package size was not. |
| R8 | 2.2k | 0207_10 | Component family was inferred, but package size was not. |
| R9 | 2.2k | 0207_10 | Component family was inferred, but package size was not. |
| R10 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | 31-XX | B3F-31XX | No supported OOMP component family could be inferred. |
| S2 | 31-XX | B3F-31XX | No supported OOMP component family could be inferred. |
| S3 | 31-XX | B3F-31XX | No supported OOMP component family could be inferred. |
| SW1 | OS102011MA1Q | OS102011MA1Q | No supported OOMP component family could be inferred. |
| TM1 | 10K | CA6H | No supported OOMP component family could be inferred. |
| U$1 | TS12864A | TS12864 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **978 DRC violations** (810 errors and 168 warnings) and **54 unconnected items**. 28 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/monochron)
