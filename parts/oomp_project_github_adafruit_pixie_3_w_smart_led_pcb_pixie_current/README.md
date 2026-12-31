# Pixie

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 34 footprints. The last render placed 8 component models. Check model coverage for IC1, R5, Q3, Q6, Q1, R1, Q5, Q4, R3, Q2, LED1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IN0, OUT0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R1, R3, R5 | 3 | [`electronic_resistor_1206_1_74_ohm`](https://oom.lt/electronic_resistor_1206_1_74_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R2, R4, R6 | 3 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R9 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_33_ohm`](https://oom.lt/electronic_resistor_0603_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | PIC12(L)F157X | MSOP-8 | No supported OOMP component family could be inferred. |
| LED1 | RGBLED_CA | RGBLED3W4PIN | Component family was inferred, but package size was not. |
| Q1 | IRLML2060TRPBF | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | IRLML2060TRPBF | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q5 | IRLML2060TRPBF | SOT23-3 | Component family was inferred, but package size was not. |
| Q6 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **67 DRC violations** (12 errors and 55 warnings) and **17 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Pixie-3W-Smart-LED-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [rgb](../../navigation/board_pattern/lighting/rgb/README.md) / [example_0001](../board_pattern_lighting_rgb/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pixie modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0459/README.md) |

[Microcontroller](#circuit-1) | [Low side mosfet](#circuit-2) | [Series resistor](#circuit-3) | [Power and data header](#circuit-4) | [Rgb led](#circuit-5) | [5V rail bypass](#circuit-6) | [Test contacts](#circuit-7)

<a name="circuit-1"></a>
### Microcontroller · IC1 · PIC12(L)F157X

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [pic12](../../navigation/functional_block/controller/microcontroller/pic12/README.md) / [example_0001](../functional_block_controller_microcontroller_pic12/example/example_0001/README.md)<br>↳ Local bypass · C1 22uF,6.3V · Net-(IC1-VDD) to DGND | IC1 PIC12(L)F157X (unmatched) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C1 22uF,6.3V](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-2"></a>
### Low side mosfet · 3 × IRLML2060TRPBF

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Low side mosfet · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0001](../functional_block_drive_low_side_mosfet/example/example_0001/README.md) | Q1 IRLML2060TRPBF (unmatched) · Q2 MMBT2222A (unmatched) · [R1 1.74 0.25W](https://oom.lt/electronic_resistor_1206_1_74_ohm) · [R2 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B3 · Low side mosfet · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0002](../functional_block_drive_low_side_mosfet/example/example_0002/README.md) | Q3 IRLML2060TRPBF (unmatched) · Q4 MMBT2222A (unmatched) · [R3 1.74 0.25W](https://oom.lt/electronic_resistor_1206_1_74_ohm) · [R4 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B4 · Low side mosfet · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0003](../functional_block_drive_low_side_mosfet/example/example_0003/README.md) | Q5 IRLML2060TRPBF (unmatched) · Q6 MMBT2222A (unmatched) · [R5 1.74 0.25W](https://oom.lt/electronic_resistor_1206_1_74_ohm) · [R6 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |

<a name="circuit-3"></a>
### Series resistor · R8 · 33

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Series resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0013](../functional_block_drive_series_resistor/example/example_0013/README.md) | [R8 33](https://oom.lt/electronic_resistor_0603_33_ohm) |

<a name="circuit-4"></a>
### Power and data header · 2 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · IN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [pixel](../../navigation/functional_block/connector/header/pixel/README.md) / [example_0001](../functional_block_connector_header_pixel/example/example_0001/README.md)<br>IN0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [IN0 M030.1PWR+SIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B7 · Power and data header · OUT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [pixel](../../navigation/functional_block/connector/header/pixel/README.md) / [example_0002](../functional_block_connector_header_pixel/example/example_0002/README.md)<br>OUT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [OUT0 M030.1PWR+SIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-5"></a>
### Rgb led · LED1 · RGBLED_CA

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rgb led · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0001](../functional_block_indicator_rgb_led/example/example_0001/README.md) | LED1 RGBLED_CA (unmatched) |

<a name="circuit-6"></a>
### 5V rail bypass · C2 · 22uF,6.3V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0484](../functional_block_power_supply_bypass/example/example_0484/README.md) | [C2 22uF,6.3V](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-7"></a>
### Test contacts · 3 × TEST-POINT3X4

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · !MCLR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0238](../functional_block_test_contact/example/example_0238/README.md) | !MCLR0 TEST-POINT3X4 (unmatched) |
| [B11 · Test contacts · PGC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0239](../functional_block_test_contact/example/example_0239/README.md) | PGC0 TEST-POINT3X4 (unmatched) |
| [B12 · Test contacts · PGD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7d7007&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0240](../functional_block_test_contact/example/example_0240/README.md) | PGD0 TEST-POINT3X4 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 gives PIC12(L)F157X without exact variant. PGD and PGC share red and green drive. R9 separates DGND and GND.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [IN0](oomp_normalized/presentation/functional_blocks.html#B6) | Pixel in | DIN feeds IC1 RA5. Pins 1 and 3 carry 5V and GND. |
| [OUT0](oomp_normalized/presentation/functional_blocks.html#B7) | Pixel out | DOUT from RA4 reaches pin 2 via R8. Pins 1 and 3 carry 5V and GND. |
<!-- catalogue-blocks:end -->
