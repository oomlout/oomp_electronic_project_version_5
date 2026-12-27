# hardware/ATmega128RFA1-DevBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 45 eligible references (60.0%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 52 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C12 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C7, C8 | 4 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C14 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C11 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C15 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP5, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2, LED3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0402_390_ohm`](https://oom.lt/electronic_resistor_0402_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | ANTENNA2SMD5 | ANTENNA-CHIP5 | No supported OOMP component family could be inferred. |
| B1 | 748421245 | BALUN | No supported OOMP component family could be inferred. |
| C9 | 0.75pF | 0402-CAP | The exact normalized component is not present in the OOMP parts directory. |
| C16 | JUMP | 0402-CAP | The component value could not be normalized into an OOMP ID. |
| C17 | JUMP | 0402-CAP | The component value could not be normalized into an OOMP ID. |
| J1 | ISP | 2X3-NS | No supported OOMP component family could be inferred. |
| J2 | ARDUINO_UNO_R3 | ARDUINO_UNO_R3 | No supported OOMP component family could be inferred. |
| J3 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP6 | M02JST-PTH-2 | JST-2-PTH | No supported OOMP component family could be inferred. |
| JP8 | M023.5MM-NO_SILK | SCREWTERMINAL-3.5MM-2-NS | No supported OOMP component family could be inferred. |
| JP9 | FTDI | FTDI_BASIC | No supported OOMP component family could be inferred. |
| R3 | 240 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPST-SMD-A | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| U1 | ATMEGA128RFA1 | QFN-64 | No supported OOMP component family could be inferred. |
| U2 | LM1117 | SOT223 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| Y2 | 32.768kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ATmega128RFA1_Dev)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [arduino](../../navigation/board_pattern/mcu_breakout/arduino/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/arduino/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ATmega128 RFA1 Dev Board modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Rf](#rf-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/indicator/activity/sparkfun/spar_1832cb/README.md) | [LED2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_1832cb_b2](../../navigation/functional_block/indicator/activity/sparkfun/spar_1832cb_b2/README.md) | [LED3 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/indicator/status/power/sparkfun/spar_1832cb/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA128RFA1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega128rfa1](../../navigation/functional_block/controller/microcontroller/atmega128rfa1/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega128rfa1/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/controller/microcontroller/atmega128rfa1/sparkfun/spar_1832cb/README.md) | U1 ATMEGA128RFA1 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · LM1117](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_1832cb/README.md) | U2 LM1117 (unmatched) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1832cb/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B33 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_120de7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_120de7/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_66f9ca](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_66f9ca/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1832cb_b37](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1832cb_b37/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1832cb_b38](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1832cb_b38/README.md) | [C12 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1832cb_b39](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1832cb_b39/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B38 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1832cb_b38](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1832cb_b38/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B39 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1832cb_b38](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1832cb_b38/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1832cb/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1832cb_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1832cb_b7/README.md) | [C9 0.75pF](https://oom.lt/electronic_capacitor_0402_0_75_pico_farad) (candidate) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1832cb_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1832cb_b8/README.md) | [C11 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1832cb/README.md) | [R3 240](https://oom.lt/electronic_resistor_0402_240_ohm) (candidate) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1832cb_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1832cb_b12/README.md) | [R4 390](https://oom.lt/electronic_resistor_0402_390_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_1832cb_b11](../../navigation/functional_block/clock/crystal/sparkfun/spar_1832cb_b11/README.md) | Y1 16MHz (unmatched) |
| [B12 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_1832cb_b12](../../navigation/functional_block/clock/crystal/sparkfun/spar_1832cb_b12/README.md) | Y2 32.768kHz (unmatched) |
| [B13 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [sparkfun](../../navigation/functional_block/clock/load_capacitor/sparkfun/README.md) / [spar_1832cb_b13](../../navigation/functional_block/clock/load_capacitor/sparkfun/spar_1832cb_b13/README.md) | [C5 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |
| [B14 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [sparkfun](../../navigation/functional_block/clock/load_capacitor/sparkfun/README.md) / [spar_1832cb_b14](../../navigation/functional_block/clock/load_capacitor/sparkfun/spar_1832cb_b14/README.md) | [C6 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |
| [B15 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [sparkfun](../../navigation/functional_block/clock/load_capacitor/sparkfun/README.md) / [spar_1832cb_b15](../../navigation/functional_block/clock/load_capacitor/sparkfun/spar_1832cb_b15/README.md) | [C7 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |
| [B16 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [sparkfun](../../navigation/functional_block/clock/load_capacitor/sparkfun/README.md) / [spar_1832cb_b16_revision_2](../../navigation/functional_block/clock/load_capacitor/sparkfun/spar_1832cb_b16_revision_2/README.md) | [C8 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/configuration/strap/sparkfun/spar_1832cb/README.md) | SJ1 SOLDERJUMPERTRACE (unmatched) |
| [B18 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_1832cb_b20](../../navigation/functional_block/configuration/strap/sparkfun/spar_1832cb_b20/README.md) | SJ2 SOLDERJUMPERTRACE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/connector/arduino/sparkfun/spar_1832cb/README.md) | J2 ARDUINO_UNO_R3 (unmatched) |
| [B20 · FTDI serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/connector/contact/sparkfun/spar_1832cb/README.md) | JP9 FTDI (unmatched) |
| [B21 · AVR programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/connector/header/sparkfun/spar_1832cb/README.md) | J1 ISP (unmatched) |
| [B22 · Extra analog](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/connector/header/sparkfun/spar_605436/README.md) | [JP1 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B23 · Clock and test](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1832cb_b27](../../navigation/functional_block/connector/header/sparkfun/spar_1832cb_b27/README.md) | [JP5 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · Power input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1832cb_b24](../../navigation/functional_block/connector/header/sparkfun/spar_1832cb_b24/README.md) | [JP7 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B25 · Port G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1832cb_b29](../../navigation/functional_block/connector/header/sparkfun/spar_1832cb_b29/README.md) | [JP2 M041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B26 · Second serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1832cb_b30](../../navigation/functional_block/connector/header/sparkfun/spar_1832cb_b30/README.md) | [JP3 M06SIP-NS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B27 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/connector/jst/sparkfun/spar_1832cb/README.md) | JP6 M02JST-PTH-2 (unmatched) |
| [B28 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [sparkfun](../../navigation/functional_block/connector/power/barrel/sparkfun/README.md) / [spar_1832cb_b28](../../navigation/functional_block/connector/power/barrel/sparkfun/spar_1832cb_b28/README.md) | J3 POWER_JACKPTH_LOCK (unmatched) |
| [B29 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/connector/terminal/sparkfun/spar_1832cb/README.md) | JP8 M023.5MM-NO_SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/input/switch/sparkfun/spar_1832cb/README.md) | S1 SWITCH-MOMENTARY-2SMD (unmatched) |
| [B31 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_1832cb_b31](../../navigation/functional_block/input/switch/sparkfun/spar_1832cb_b31/README.md) | S2 SWITCH-SPST-SMD-A (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_1832cb/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Rf blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [antenna](../../navigation/functional_block/rf/antenna/README.md) / [sparkfun](../../navigation/functional_block/rf/antenna/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/rf/antenna/sparkfun/spar_1832cb/README.md) | A1 ANTENNA2SMD5 (unmatched) |
| [B42 · Balun](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [balun](../../navigation/functional_block/rf/balun/README.md) / [sparkfun](../../navigation/functional_block/rf/balun/sparkfun/README.md) / [spar_1832cb_b42](../../navigation/functional_block/rf/balun/sparkfun/spar_1832cb_b42/README.md) | B1 748421245 (unmatched) |
| [B43 · Matching link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [matching_link](../../navigation/functional_block/rf/matching_link/README.md) / [sparkfun](../../navigation/functional_block/rf/matching_link/sparkfun/README.md) / [spar_1832cb](../../navigation/functional_block/rf/matching_link/sparkfun/spar_1832cb/README.md) | C16 JUMP (unmatched) |
| [B44 · Matching link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [rf](../../navigation/functional_block/rf/README.md) / [matching_link](../../navigation/functional_block/rf/matching_link/README.md) / [sparkfun](../../navigation/functional_block/rf/matching_link/sparkfun/README.md) / [spar_1832cb_b44](../../navigation/functional_block/rf/matching_link/sparkfun/spar_1832cb_b44/README.md) | C17 JUMP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

C16 and C17 are marked JUMP between U1 and B1. SJ1 and SJ2 connect CLKI and TST to ground. Check links before using JP5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

44 blocks · 206 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino shield | RX0 and TX0, SPI with SSN, SCL and SDA, A0 to A5 and port B and E signals reach U1. IOREF is open. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B20) | FTDI serial | RX0 and TX0 reach U1 and J2. C15 couples DTR to RESET. 3.3V and ground are present. CTS is open. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B21) | AVR programming | MISO, MOSI, SCK and RESET reach U1 with 3.3V and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B22) | Extra analog | A6 and A7 extend the analog inputs on J2. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B23) | Clock and test | CLKI and TST also reach ground links SJ1 and SJ2. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B24) | Power input | Ground and the input to S2 share J3, JP6 and JP8. S2 can switch this feed onto VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Port G | PG0, PG1, PG2 and PG5 connect to U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Second serial | RX1 and TX1 reach U1 alongside PD4 to PD7. |
<!-- catalogue-blocks:end -->
