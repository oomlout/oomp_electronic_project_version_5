# menta

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 31 eligible references (32.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 60 footprints. The last render placed 6 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | `mechanical_mounting_hole_3_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP2, JP7 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4, JP5 | 2 | `electronic_connector_header_2_54_mm_pitch_through_hole_8_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR_SEL0 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 10uF/25V | E2,5-6 | Component family was inferred, but package size was not. |
| C4 | 100/6VuF | E2,5-6 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C6 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C7 | 100/6VuF | E2,5-6 | Component family was inferred, but package size was not. |
| D1 | 1N4001 | DO41-10 | Component family was inferred, but package size was not. |
| D2 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| D3 | Green | LED3MM | Component family was inferred, but package size was not. |
| IC1 | ATMEGA168P | DIL28_3 | No supported OOMP component family could be inferred. |
| IC2 | MCP1700INLINE | TO92-INLINE | No supported OOMP component family could be inferred. |
| IC3 | 78T05 | TO220H | No supported OOMP component family could be inferred. |
| J1 | 2.1MMJACK | PJ-102A | No supported OOMP component family could be inferred. |
| JP3 | PINHD-2X3 | 2X03 | No supported OOMP component family could be inferred. |
| R1 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | RESET | B3F-10XX | No supported OOMP component family could be inferred. |
| U$2 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |
| X1 | 16.00MHz | CERM_OSC | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **799 DRC violations** (543 errors and 256 warnings) and **21 unconnected items**. 20 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Menta-PCB)
