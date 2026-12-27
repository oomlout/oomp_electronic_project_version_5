# Adafruit Switchable USB Type A to C Breakout Board

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_switchable_usb_type_a_to_c_breakout_board_pcb_adafruit_switchable_usb_type_a_to_c_breakout_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **8 of 11 eligible references (72.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 41 footprints. The last render placed 4 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SW1 | SDA04H1SBD | DIPSWITCH_4PIN | No supported OOMP component family could be inferred. |
| X1 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X2 | USB A Host | USB_HOST-PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Switchable-USB-Type-A-to-C-Breakout-Board-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_switchable_usb_type_a_to_c_breakout_board_pcb_adafruit_switchable_usb_type_a_to_c_breakout_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_switch](../../navigation/board_pattern/interface/usb_switch/README.md) / [adafruit](../../navigation/board_pattern/interface/usb_switch/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Switchable USB Type A to C Breakout Board modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Cc pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [adafruit](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/README.md) / [adaf_873d63](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/adaf_873d63/README.md) | [R1 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B2 · Cc pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [adafruit](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/README.md) / [adaf_873d63_b2](../../navigation/functional_block/communication/usb/cc_pulldown/adafruit/adaf_873d63_b2/README.md) | [R2 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_873d63](../../navigation/functional_block/connector/header/adafruit/adaf_873d63/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_873d63_b4](../../navigation/functional_block/connector/header/adafruit/adaf_873d63_b4/README.md) | [JP2 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B5 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_873d63](../../navigation/functional_block/connector/usb/adafruit/adaf_873d63/README.md) | X2 USB A Host (unmatched) |
| [B6 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_873d63_b6](../../navigation/functional_block/connector/usb/adafruit/adaf_873d63_b6/README.md) | [X1 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=873d63&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_873d63](../../navigation/functional_block/input/switch/adafruit/adaf_873d63/README.md) | SW1 SDA04H1SBD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW1 switches both data lines, V and G between the two headers. CC pull-downs return to G_F on the Type C side.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
