# Adafruit NeoPixel Ring 16

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 28 eligible references (14.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 32 footprints. The last render placed 0 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C-USC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C2 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C3 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C4 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C5 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C6 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C7 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C8 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| LED1 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED2 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED3 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED4 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED5 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED6 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED7 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED8 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED9 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED10 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED11 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED12 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED13 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED14 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED15 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |
| LED16 | WS28115050 | WS28115050 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **253 DRC violations** (20 errors and 233 warnings) and **35 unconnected items**. 24 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPixel-Ring)
