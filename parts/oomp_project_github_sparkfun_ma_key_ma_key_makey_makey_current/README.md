# Hardware/makey_makey

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **39 of 68 eligible references (57.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 73 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP5, JP6, JP7, JP8, JP10, JP11, LEFT0, SPACE0, UP0 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1, LED2, LED3, LED4, LED5, LED6 | 6 | [`electronic_led_1206_bottom_green`](https://oom.lt/electronic_led_1206_bottom_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| LED7, LED10, LED11 | 3 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED8, LED9 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16, R19, R23 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17, R18, R20, R21, R22 | 5 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CLICK0 | M01ALLIGATOR-3MM | 1X01_ALLIGATOR_3MM | Component family was inferred, but package size was not. |
| DOWN0 | M01ALLIGATOR-3MM | 1X01_ALLIGATOR_3MM | Component family was inferred, but package size was not. |
| F1 | 500mA | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| JP3 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP12 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP13 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| JP14 | M06SMD-STRAIGHT-COMBO | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| R4 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R14 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R24 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R25 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R26 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R27 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R28 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R29 | 22M | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| RIGHT0 | M01ALLIGATOR-3MM | 1X01_ALLIGATOR_3MM | Component family was inferred, but package size was not. |
| U1 | ATMEGA32U4TQFP | TQFP44 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MaKeyMaKey)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ma_key_ma_key_makey_makey_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [touch](../../navigation/board_pattern/input/touch/README.md) / [sparkfun](../../navigation/board_pattern/input/touch/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="makey makey modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal load](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0165](../functional_block_clock_crystal/example/example_0165/README.md) | Y1 16MHz (unmatched) · [C3 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0802](../functional_block_indicator_activity/example/example_0802/README.md) | [LED8 GREEN](https://oom.lt/electronic_led_0603_green) · [R18 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0803](../functional_block_indicator_activity/example/example_0803/README.md) | [LED9 GREEN](https://oom.lt/electronic_led_0603_green) · [R17 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0804](../functional_block_indicator_activity/example/example_0804/README.md) | [LED10 RED](https://oom.lt/electronic_led_0603_red) · [R19 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0805](../functional_block_indicator_activity/example/example_0805/README.md) | [LED11 RED](https://oom.lt/electronic_led_0603_red) · [R16 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0305](../functional_block_indicator_status_power/example/example_0305/README.md) | [LED7 RED](https://oom.lt/electronic_led_0603_red) · [R23 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B54 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0411](../functional_block_indicator_status/example/example_0411/README.md) | [LED1 GREEN](https://oom.lt/electronic_led_1206_bottom_green) |
| [B55 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0412](../functional_block_indicator_status/example/example_0412/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_1206_bottom_green) |
| [B56 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0413](../functional_block_indicator_status/example/example_0413/README.md) | [LED3 GREEN](https://oom.lt/electronic_led_1206_bottom_green) |
| [B57 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0414](../functional_block_indicator_status/example/example_0414/README.md) | [LED4 GREEN](https://oom.lt/electronic_led_1206_bottom_green) |
| [B58 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0415](../functional_block_indicator_status/example/example_0415/README.md) | [LED5 GREEN](https://oom.lt/electronic_led_1206_bottom_green) |
| [B59 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0416](../functional_block_indicator_status/example/example_0416/README.md) | [LED6 GREEN](https://oom.lt/electronic_led_1206_bottom_green) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ATMEGA32U4TQFP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [example_0013](../functional_block_controller_microcontroller_atmega32u4/example/example_0013/README.md) | U1 ATMEGA32U4TQFP (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1456](../functional_block_analog_capacitor/example/example_1456/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1418](../functional_block_analog_capacitor/example/example_1418/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1418](../functional_block_analog_capacitor/example/example_1418/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1457](../functional_block_analog_capacitor/example/example_1457/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1458](../functional_block_analog_capacitor/example/example_1458/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1705](../functional_block_analog_rail_bias/example/example_1705/README.md) | [R24 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1706](../functional_block_analog_rail_bias/example/example_1706/README.md) | [R25 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1707](../functional_block_analog_rail_bias/example/example_1707/README.md) | [R26 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1708](../functional_block_analog_rail_bias/example/example_1708/README.md) | [R27 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1709](../functional_block_analog_rail_bias/example/example_1709/README.md) | [R28 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1710](../functional_block_analog_rail_bias/example/example_1710/README.md) | [R29 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1025](../functional_block_analog_resistor/example/example_1025/README.md) | [R1 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1026](../functional_block_analog_resistor/example/example_1026/README.md) | [R2 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1027](../functional_block_analog_resistor/example/example_1027/README.md) | [R10 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1028](../functional_block_analog_resistor/example/example_1028/README.md) | [R11 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1029](../functional_block_analog_resistor/example/example_1029/README.md) | [R12 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1030](../functional_block_analog_resistor/example/example_1030/README.md) | [R13 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B25 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1031](../functional_block_analog_resistor/example/example_1031/README.md) | [R14 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B26 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1032](../functional_block_analog_resistor/example/example_1032/README.md) | [R15 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B27 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1033](../functional_block_analog_resistor/example/example_1033/README.md) | [R4 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B28 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1034](../functional_block_analog_resistor/example/example_1034/README.md) | [R5 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B29 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1035](../functional_block_analog_resistor/example/example_1035/README.md) | [R6 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B30 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1036](../functional_block_analog_resistor/example/example_1036/README.md) | [R7 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B31 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1037](../functional_block_analog_resistor/example/example_1037/README.md) | [R8 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B32 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1038](../functional_block_analog_resistor/example/example_1038/README.md) | [R9 22M](https://oom.lt/electronic_resistor_0603_22000000_ohm) (candidate) |
| [B33 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1039](../functional_block_analog_resistor/example/example_1039/README.md) | [R20 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B34 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1040](../functional_block_analog_resistor/example/example_1040/README.md) | [R21 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B35 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1041](../functional_block_analog_resistor/example/example_1041/README.md) | [R22 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0864](../functional_block_configuration_strap/example/example_0864/README.md) | SJ1 Pull-ups (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0365](../functional_block_connector_contact/example/example_0365/README.md) | CLICK0 M01ALLIGATOR-3MM (unmatched) |
| [B38 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0366](../functional_block_connector_contact/example/example_0366/README.md) | DOWN0 M01ALLIGATOR-3MM (unmatched) |
| [B39 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0367](../functional_block_connector_contact/example/example_0367/README.md) | [JP10 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B40 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0367](../functional_block_connector_contact/example/example_0367/README.md) | [JP11 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B41 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0367](../functional_block_connector_contact/example/example_0367/README.md) | [JP5 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0367](../functional_block_connector_contact/example/example_0367/README.md) | [JP6 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0367](../functional_block_connector_contact/example/example_0367/README.md) | [JP7 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0367](../functional_block_connector_contact/example/example_0367/README.md) | [JP8 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B45 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0368](../functional_block_connector_contact/example/example_0368/README.md) | [LEFT0 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B46 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0369](../functional_block_connector_contact/example/example_0369/README.md) | RIGHT0 M01ALLIGATOR-3MM (unmatched) |
| [B47 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0370](../functional_block_connector_contact/example/example_0370/README.md) | [SPACE0 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B48 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0371](../functional_block_connector_contact/example/example_0371/README.md) | [UP0 M01ALLIGATOR-3MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) (candidate) |
| [B49 · Input contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2509](../functional_block_connector_header/example/example_2509/README.md) | JP12 M06SMD-STRAIGHT-COMBO (unmatched) |
| [B50 · Input contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2510](../functional_block_connector_header/example/example_2510/README.md) | JP13 M06SMD-STRAIGHT-COMBO (unmatched) |
| [B51 · Auxiliary row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2511](../functional_block_connector_header/example/example_2511/README.md) | JP14 M06SMD-STRAIGHT-COMBO (unmatched) |
| [B52 · Earth contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2512](../functional_block_connector_header/example/example_2512/README.md) | JP3 M06SMD-STRAIGHT-COMBO (unmatched) |
| [B53 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0323](../functional_block_connector_usb/example/example_0323/README.md) | X1 USBSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B60 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B61 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0138](../functional_block_programming_reset_bias/example/example_0138/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B62 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b245f0&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0044](../functional_block_protection_overcurrent/example/example_0044/README.md) | F1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The alligator sites serve individual inputs and earth returns. JP3 commons six lands to GND. U1 uses a USB pair through R1 and R2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

62 blocks · 222 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP12](oomp_normalized/presentation/functional_blocks.html#B49) | Input contacts | A0 to A5 reach U1. Check high resistance branches and electrode conditions. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B50) | Input contacts | D0 to D5 reach U1. Check shared high resistance bias paths. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B51) | Auxiliary row | D14 to D16, RESET, VCC and GND. Check pin order before programming. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B52) | Earth contacts | All six pads share GND with the clip returns. |
<!-- catalogue-blocks:end -->
