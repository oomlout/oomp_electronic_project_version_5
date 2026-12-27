# Adafruit NeoPixel Ring 60 Quarter

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_60_quarter_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_60_quarter_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **16 of 28 eligible references (57.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 38 footprints. The last render placed 1 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8, LED9, LED10, LED11, LED12, LED13, LED14, LED15 | 15 | [`electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C4 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C5 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C6 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C7 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C9 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C10 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C11 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C13 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C14 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| U$1 | RING_END_CONN_X3 | RING_END_CONN_X3 | No supported OOMP component family could be inferred. |
| U$2 | RING_END_CONN_X3 | RING_END_CONN_X3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **262 DRC violations** (25 errors and 237 warnings) and **88 unconnected items**. 33 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPixel-Ring)


<!-- catalogue-blocks:start -->
## Functional blocks

15 pixels have successive DO to DI connections. U$1 feeds R1. U$2 carries the last data output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 94 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (470 ohm, other side U$1.2)

Output side · U$2.2
<!-- catalogue-blocks:end -->
