# Adafruit Feather M4 Express CAN

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **31 of 49 eligible references (63.3%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 68 other references. The PCB contains 63 footprints. The last render placed 29 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8, C13, C16, C17 | 7 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C10, C11, C12, C14, C15 | 6 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C18 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R5, R6, R7 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R12, R13 | 3 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | MBR540 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | TCAN1051HGV | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| IC3 | AP3602 | SOT23-6 | No supported OOMP component family could be inferred. |
| L2 | 10uH | INDUCTOR_1007 | Component family was inferred, but package size was not. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| Q3 | DMG341 | SOT23-R | Component family was inferred, but package size was not. |
| R9 | 100K | RESPACK_4X0603_NO | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R10 | 60 ohm | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 60 ohm | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | 2MB Flash | USON8 | No supported OOMP component family could be inferred. |
| U2 | AP2112-3.3 | SOT23-5@1 | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U$14 | ATSAMD51J | PQFN64-1 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X2 | 32.768 | XTAL3215 | No supported OOMP component family could be inferred. |
| X4 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X6 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **428 DRC violations** (196 errors and 232 warnings) and **62 unconnected items**. 22 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-M4-CAN-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [feather](../../navigation/board_pattern/mcu_breakout/feather/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/feather/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Feather M4 Express CAN modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Cell charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [adafruit](../../navigation/functional_block/battery/charger/mcp73831/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/battery/charger/mcp73831/adafruit/adaf_abf90f/README.md) | U3 MCP73831T-2ACI/OT (unmatched) · [R8 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CAN termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [termination](../../navigation/functional_block/communication/can/termination/README.md) / [adafruit](../../navigation/functional_block/communication/can/termination/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/communication/can/termination/adafruit/adaf_abf90f/README.md) | [R10 60 ohm](https://oom.lt/electronic_resistor_0805_60_ohm) (candidate) · SJ2 SOLDERJUMPER_CLOSED (unmatched) · [R11 60 ohm](https://oom.lt/electronic_resistor_0805_60_ohm) (candidate) |
| [B25 · Transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [transceiver](../../navigation/functional_block/communication/can/transceiver/README.md) / [adafruit](../../navigation/functional_block/communication/can/transceiver/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/communication/can/transceiver/adafruit/adaf_abf90f/README.md) | IC1 TCAN1051HGV (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_abf90f/README.md) | R9 100K (unmatched) |
| [B26 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_4f26bd](../../navigation/functional_block/configuration/strap/adafruit/adaf_4f26bd/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/indicator/activity/adafruit/adaf_abf90f/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0603) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_abf90f_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_abf90f_b5/README.md) | [L0 RED](https://oom.lt/electronic_led_0603_red) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B32 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/indicator/status/adafruit/adaf_abf90f/README.md) | LED1 WS2812B3535 (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATSAMD51J](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd51j](../../navigation/functional_block/controller/microcontroller/atsamd51j/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd51j/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/controller/microcontroller/atsamd51j/adafruit/adaf_abf90f/README.md) | U$14 ATSAMD51J (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_abf90f/README.md) | U2 AP2112-3.3 (unmatched) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C11 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_764437](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_764437/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a39afc](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a39afc/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a3a917/README.md) | [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B38 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_cfb632_b19](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_cfb632_b19/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B39 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_cfb632_b19](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_cfb632_b19/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B40 · Charge pump](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [adafruit](../../navigation/functional_block/power_supply/charge_pump/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/power_supply/charge_pump/adafruit/adaf_abf90f/README.md) | IC3 AP3602 (unmatched) |
| [B41 · Inductor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [adafruit](../../navigation/functional_block/power_supply/inductor/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/power_supply/inductor/adafruit/adaf_82375b/README.md) | L2 10uH (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/analog/capacitor/adafruit/adaf_82375b/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/analog/capacitor/adafruit/adaf_abf90f/README.md) | [C17 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_27b301](../../navigation/functional_block/analog/capacitor/adafruit/adaf_27b301/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_82375b_b9](../../navigation/functional_block/analog/capacitor/adafruit/adaf_82375b_b9/README.md) | [C12 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/analog/capacitor/adafruit/adaf_512806/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_82375b_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_82375b_b11/README.md) | [C15 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_abf90f_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_abf90f_b14/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_abf90f_b15](../../navigation/functional_block/analog/capacitor/adafruit/adaf_abf90f_b15/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_abf90f_b16](../../navigation/functional_block/analog/capacitor/adafruit/adaf_abf90f_b16/README.md) | [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B17 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_27b301](../../navigation/functional_block/analog/diode/adafruit/adaf_27b301/README.md) | [D4 MBR540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_82375b/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_82375b_b16](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_82375b_b16/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b60507_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b60507_b12/README.md) | [R12 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b60507_b13](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b60507_b13/README.md) | [R13 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/analog/resistor/adafruit/adaf_82375b/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B23 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/analog/transistor/adafruit/adaf_82375b/README.md) | Q3 DMG341 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/clock/crystal/adafruit/adaf_abf90f/README.md) | X2 32.768 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Feather bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_4da17b](../../navigation/functional_block/connector/header/adafruit/adaf_4da17b/README.md) | [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B28 · Feather serial I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/connector/header/adafruit/adaf_82375b/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B29 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_abf90f](../../navigation/functional_block/connector/jst/adafruit/adaf_abf90f/README.md) | X1 JSTPH (unmatched) |
| [B30 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_772258](../../navigation/functional_block/connector/terminal/adafruit/adaf_772258/README.md) | X4 3.5mm (unmatched) |
| [B31 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/connector/usb/adafruit/adaf_53b5b4/README.md) | [X6 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c074e0_b40](../../navigation/functional_block/input/switch/adafruit/adaf_c074e0_b40/README.md) | SW1 KMR2 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Qspi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [qspi](../../navigation/functional_block/memory/flash/qspi/README.md) / [adafruit](../../navigation/functional_block/memory/flash/qspi/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/memory/flash/qspi/adafruit/adaf_82375b/README.md) | U1 2MB Flash (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_82375b](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_82375b/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/test/contact/adafruit/adaf_dd3878/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_dd3878_b24](../../navigation/functional_block/test/contact/adafruit/adaf_dd3878_b24/README.md) | TP2 TESTPOINTROUND1.5MM (unmatched) |
| [B45 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_27b301](../../navigation/functional_block/test/contact/adafruit/adaf_27b301/README.md) | D+1 TPB1,27 (unmatched) |
| [B46 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_27b301_b38](../../navigation/functional_block/test/contact/adafruit/adaf_27b301_b38/README.md) | D-1 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 links AREF to +3V3. External QSPI flash uses four dedicated data lines. SJ2 controls CAN termination.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

46 blocks · 233 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B27) | Feather bus | SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B28) | Feather serial I/O | SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset.  |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B32)

Input side · U$14.63

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
