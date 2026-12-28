# Hardware/RedBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_red_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 59 eligible references (50.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 65 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C8, C10, C12, C14 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C13 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED3 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED4 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R6, R7, R8, R9 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R11, R13 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R10 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | 6V/0.5A | 1206 | No supported OOMP component family could be inferred. |
| IC3 | LM1117 | SOT223-ALT1 | No supported OOMP component family could be inferred. |
| J2 | ICSP | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| J3 | POWER_JACKSUPER_BOMB_DIGITY | POWER_JACK_SMD_OVERPASTE_SUPER_BOMB_DIGITY | No supported OOMP component family could be inferred. |
| JP2 | M10SMD_COMBO | 1X10_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP10 | JP10 | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP11 | IOL | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP12 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP13 | AD | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 1A/60V/500mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| R14 | 715 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 240 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| TP1 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP2 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP3 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP4 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP5 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP6 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| U1 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_red_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [arduino](../../navigation/board_pattern/mcu_breakout/arduino/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/arduino/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Red Board modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0931](../functional_block_indicator_activity/example/example_0931/README.md) | [LED1 Blue](https://oom.lt/electronic_led_1206_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0348](../functional_block_indicator_status_power/example/example_0348/README.md) | [LED2 Green](https://oom.lt/electronic_led_1206_green) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0932](../functional_block_indicator_activity/example/example_0932/README.md) | [LED3 Red](https://oom.lt/electronic_led_1206_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0933](../functional_block_indicator_activity/example/example_0933/README.md) | [LED4 Yellow](https://oom.lt/electronic_led_1206_yellow) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328P_TQFP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0012](../functional_block_controller_microcontroller_atmega328/example/example_0012/README.md) | U4 ATMEGA328P_TQFP (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · LM1117](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0116](../functional_block_power_supply_linear_regulator/example/example_0116/README.md) | IC3 LM1117 (unmatched) |
| [B7 · MIC5205](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0018](../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md) | U2 MIC5205 (unmatched) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1402](../functional_block_power_supply_bypass/example/example_1402/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1404](../functional_block_power_supply_bypass/example/example_1404/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1421](../functional_block_power_supply_bypass/example/example_1421/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B38 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1406](../functional_block_power_supply_bypass/example/example_1406/README.md) | C5 47uF (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1683](../functional_block_analog_capacitor/example/example_1683/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1684](../functional_block_analog_capacitor/example/example_1684/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0900](../functional_block_analog_capacitor/example/example_0900/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1687](../functional_block_analog_capacitor/example/example_1687/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0901](../functional_block_analog_capacitor/example/example_0901/README.md) | [C13 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0902](../functional_block_analog_capacitor/example/example_0902/README.md) | [C9 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |
| [B14 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0590](../functional_block_analog_diode/example/example_0590/README.md) | D1 MBRA140 (unmatched) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1027](../functional_block_analog_rail_bias/example/example_1027/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1028](../functional_block_analog_rail_bias/example/example_1028/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2030](../functional_block_analog_rail_bias/example/example_2030/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1973](../functional_block_analog_rail_bias/example/example_1973/README.md) | [R15 240](https://oom.lt/electronic_resistor_0603_240_ohm) (candidate) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1974](../functional_block_analog_rail_bias/example/example_1974/README.md) | [R14 715](https://oom.lt/electronic_resistor_0603_715_ohm) (candidate) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1302](../functional_block_analog_resistor/example/example_1302/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1303](../functional_block_analog_resistor/example/example_1303/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0619](../functional_block_analog_resistor/example/example_0619/README.md) | [R10 27](https://oom.lt/electronic_resistor_0603_27_ohm) |
| [B23 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0620](../functional_block_analog_resistor/example/example_0620/README.md) | [R5 27](https://oom.lt/electronic_resistor_0603_27_ohm) |
| [B24 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0343](../functional_block_analog_transistor/example/example_0343/README.md) | Q1 1A/60V/500mΩ (unmatched) |
| [B25 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0183](../functional_block_analog_transistor/example/example_0183/README.md) | Q2 2N7002PW (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0185](../functional_block_clock_crystal/example/example_0185/README.md) | Y1 16MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Ft231](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [example_0003](../functional_block_communication_usb_uart_ft231/example/example_0003/README.md) | U1 FT231XS (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Analog inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2894](../functional_block_connector_header/example/example_2894/README.md) | JP13 AD (unmatched) |
| [B29 · AVR programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1586](../functional_block_connector_header/example/example_1586/README.md) | J2 ICSP (unmatched) |
| [B30 · Lower digital](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2895](../functional_block_connector_header/example/example_2895/README.md) | JP11 IOL (unmatched) |
| [B31 · Shield rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2896](../functional_block_connector_header/example/example_2896/README.md) | JP10 JP10 (unmatched) |
| [B32 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0013](../functional_block_connector_header_arduino/example/example_0013/README.md) | JP2 M10SMD_COMBO (unmatched) |
| [B33 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [example_0013](../functional_block_connector_power_barrel/example/example_0013/README.md) | J3 POWER_JACKSUPER_BOMB_DIGITY (unmatched) |
| [B34 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0212](../functional_block_connector_usb/example/example_0212/README.md) | JP12 USB-MINIB-5PIN (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0120](../functional_block_programming_reset/example/example_0120/README.md) | S1 RESET (unmatched) |
| [B40 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0096](../functional_block_programming_reset_bias/example/example_0096/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0082](../functional_block_protection_overcurrent/example/example_0082/README.md) | F1 6V/0.5A (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1133](../functional_block_test_contact/example/example_1133/README.md) | TP1 TP-3x5 (unmatched) |
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1134](../functional_block_test_contact/example/example_1134/README.md) | TP2 TP-3x5 (unmatched) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1135](../functional_block_test_contact/example/example_1135/README.md) | TP3 TP-3x5 (unmatched) |
| [B45 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1136](../functional_block_test_contact/example/example_1136/README.md) | TP4 TP-3x5 (unmatched) |
| [B46 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1137](../functional_block_test_contact/example/example_1137/README.md) | TP5 TP-3x5 (unmatched) |
| [B47 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1138](../functional_block_test_contact/example/example_1138/README.md) | TP6 TP-3x5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 handles serial via FT231XS. Q2 shifts DTR. JP2 and JP13 share AD4 and AD5. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

47 blocks · 230 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B28) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B29) | AVR programming | MISO and MOSI reach U4 with SCK, reset, ground and 5V. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B30) | Lower digital | RX-I and TX-O with digital lines 2 to 7. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B31) | Shield rails | VIN, 5V, 3.3V, reset and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B32) | Upper digital | SCK, MISO and MOSI share the row with digital I/O and AD4/SDA and AD5/SCL. |
<!-- catalogue-blocks:end -->
