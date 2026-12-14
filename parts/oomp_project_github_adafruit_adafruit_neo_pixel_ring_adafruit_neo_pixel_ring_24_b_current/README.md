# Adafruit NeoPixel Ring 24 B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_24_b_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_24_b_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 46 eligible references (65.2%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 49 footprints. The last render placed 0 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6 | 6 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8, LED9, LED10, LED11, LED12, LED13, LED14, LED15, LED16, LED17, LED18, LED19, LED20, LED21, LED22, LED23, LED24 | 24 | `electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C3 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C4 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C5 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C7 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C8 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C10 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C12 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C14 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C16 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C17 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C19 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C20 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C21 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C22 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| R1 | RESISTOR_0603_NOOUT | 0603-NO | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **340 DRC violations** (23 errors and 317 warnings) and **81 unconnected items**. 40 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPixel-Ring)
