# hardware/board/picodvi

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_picodvi_current/board_explorer.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **42 of 51 eligible references (82.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 55 footprints. The last render placed 39 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C7, C11, C22, C23, C24 | 7 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C5, C6, C8, C9, C13 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C12 | 2 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R6, R7, R8, R9, R11, R20 | 8 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R12, R13, R14, R15, R16, R17, R18, R19 | 9 | [`electronic_resistor_0402_270_ohm`](https://oom.lt/electronic_resistor_0402_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB_OTG | Connector_USB:USB_Micro-B_Molex-105017-0001 | No supported OOMP component family could be inferred. |
| J5 | NOT_HDMI_A | picodvi:HDMI-SS-53000 | No supported OOMP component family could be inferred. |
| REF** | MH_M2 | picodvi:MH_M2 | Component family was inferred, but package size was not. |
| SW1 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| SW3 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| U2 | NCP115ASN330 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U3 | W25Q16JV | Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4mm | No supported OOMP component family could be inferred. |
| Y1 | 12 M | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/PicoDVI)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_picodvi_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="picodvi modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Input](#input-blocks) | [Controller](#controller-blocks) | [Unresolved](#unresolved-blocks) | [Memory](#memory-blocks) | [Clock](#clock-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/analog/capacitor/adafruit/adaf_0d6455/README.md) | [C10 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) |
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_0d6455_b3](../../navigation/functional_block/analog/capacitor/adafruit/adaf_0d6455_b3/README.md) | [C12 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0d6455/README.md) | [R1 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B17 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455/README.md) | [R10 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B18 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b18](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b18/README.md) | [R12 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b19](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b19/README.md) | [R13 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b20](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b20/README.md) | [R14 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b21](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b21/README.md) | [R15 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b22](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b22/README.md) | [R16 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b23](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b23/README.md) | [R17 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b24](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b24/README.md) | [R18 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B25 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b25](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b25/README.md) | [R19 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0d6455_b26](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0d6455_b26/README.md) | R2  (unmatched) |
| [B27 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b27](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b27/README.md) | [R20 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B28 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b28](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b28/README.md) | [R3 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B29 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b29](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b29/README.md) | [R4 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B30 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0d6455_b30](../../navigation/functional_block/analog/resistor/adafruit/adaf_0d6455_b30/README.md) | [R5 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B31 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0d6455_b31](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0d6455_b31/README.md) | [R7 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0d6455/README.md) | [C11 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B4 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0d6455_b4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0d6455_b4/README.md) | [C22 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B5 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0d6455_b5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0d6455_b5/README.md) | [C23 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0d6455_b6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0d6455_b6/README.md) | [C24 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0d6455_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0d6455_b7/README.md) | [C7 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/indicator/status/adafruit/adaf_0d6455/README.md) | [D1 LED](https://oom.lt/electronic_led_0805) · [R6 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B9 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_0d6455_b9](../../navigation/functional_block/indicator/status/adafruit/adaf_0d6455_b9/README.md) | [D2 LED](https://oom.lt/electronic_led_0805) · [R11 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/connector/usb/adafruit/adaf_0d6455/README.md) | J1 USB_OTG (unmatched) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/connector/header/adafruit/adaf_0d6455/README.md) | [J2 Conn_01x05](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0d6455_b12](../../navigation/functional_block/connector/header/adafruit/adaf_0d6455_b12/README.md) | [J3 02x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0d6455_b13](../../navigation/functional_block/connector/header/adafruit/adaf_0d6455_b13/README.md) | [J4 02x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/connector/contact/adafruit/adaf_0d6455/README.md) | J5 NOT_HDMI_A (unmatched) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0d6455_b15](../../navigation/functional_block/connector/header/adafruit/adaf_0d6455_b15/README.md) | [J6 Conn_01x02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · I2c pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [adafruit](../../navigation/functional_block/communication/i2c_pullup/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/communication/i2c_pullup/adafruit/adaf_0d6455/README.md) | [R8 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B33 · I2c pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [adafruit](../../navigation/functional_block/communication/i2c_pullup/adafruit/README.md) / [adaf_0d6455_b33](../../navigation/functional_block/communication/i2c_pullup/adafruit/adaf_0d6455_b33/README.md) | [R9 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/input/switch/adafruit/adaf_0d6455/README.md) | SW1 SW_Push (unmatched) |
| [B35 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_0d6455_b35](../../navigation/functional_block/input/switch/adafruit/adaf_0d6455_b35/README.md) | SW2 SW_Push (unmatched) |
| [B36 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_0d6455_b36](../../navigation/functional_block/input/switch/adafruit/adaf_0d6455_b36/README.md) | SW3 SW_Push (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Microcontroller](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/controller/microcontroller/adafruit/adaf_0d6455/README.md) | [U1 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C1 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Unresolved blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/unresolved/device/adafruit/adaf_0d6455/README.md) | U2 NCP115ASN330 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/memory/flash/adafruit/adaf_0d6455/README.md) | U3 W25Q16JV (unmatched) · [C13 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d6455&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_0d6455](../../navigation/functional_block/clock/crystal/adafruit/adaf_0d6455/README.md) | Y1 12 M (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

/DVI_CK+ and /DVI_D0+ occur alongside flash nets. Preserve J5 value NOT_HDMI_A without inferring interface compliance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

40 blocks · 217 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->
