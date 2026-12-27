# Hardware/modified_eagle_files/RedBoard

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **32 of 76 eligible references (42.1%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 88 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C8, C10, C12, C14 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C13 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R8, R9 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R11, R13 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_715_ohm`](https://oom.lt/electronic_resistor_0603_715_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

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
| S1 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| VP_0 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_1 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_2 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_3 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_4 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_5 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_6 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_7 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_8 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_9 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_10 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_11 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_12 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_13 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_14 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_15 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_16 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_17 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_18 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_19 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_20 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_21 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| VP_22 | VPDEV0 | VPAC0 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard_Edge)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_edge_red_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Red Board modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Level translation](#level-translation-blocks) | [Communication](#communication-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Adjustable rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm1117](../../navigation/functional_block/power_supply/linear_regulator/lm1117/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/lm1117/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/power_supply/linear_regulator/lm1117/sparkfun/spar_ef4e7d/README.md) | IC3 LM1117 (unmatched) · [R14 715](https://oom.lt/electronic_resistor_0603_715_ohm) · [R15 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B10 · MIC5205](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_ef4e7d/README.md) | U2 MIC5205 (unmatched) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ef4e7d/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ef4e7d_b25](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ef4e7d_b25/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ef4e7d_b26](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ef4e7d_b26/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f350ea](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f350ea/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ef4e7d_b28](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ef4e7d_b28/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ef4e7d_b29](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ef4e7d_b29/README.md) | C5 47uF (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DTR translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/level_translation/mosfet/sparkfun/spar_ef4e7d/README.md) | Q2 2N7002PW (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Data filtering](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_filter/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/communication/usb_filter/sparkfun/spar_ef4e7d/README.md) | JP12 USB-MINIB-5PIN (unmatched) · [R10 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R5 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C9 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [C13 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |
| [B18 · Ft231](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft231/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/communication/usb_uart/ft231/sparkfun/spar_ef4e7d/README.md) | U1 FT231XS (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/programming/reset/sparkfun/spar_ef4e7d/README.md) | S1 RESET (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B30 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/programming/isp/sparkfun/spar_ef4e7d/README.md) | J2 ICSP (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/indicator/activity/sparkfun/spar_ef4e7d/README.md) | [LED1 Blue](https://oom.lt/electronic_led_1206_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_ef4e7d/README.md) | [LED2 Green](https://oom.lt/electronic_led_1206_green) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ef4e7d_b7](../../navigation/functional_block/indicator/activity/sparkfun/spar_ef4e7d_b7/README.md) | [LED3 Red](https://oom.lt/electronic_led_1206_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ef4e7d_b8](../../navigation/functional_block/indicator/activity/sparkfun/spar_ef4e7d_b8/README.md) | [LED4 Yellow](https://oom.lt/electronic_led_1206_yellow) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · ATMEGA328P_TQFP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_ef4e7d/README.md) | U4 ATMEGA328P_TQFP (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/analog/diode/sparkfun/spar_ef4e7d/README.md) | D1 MBRA140 (unmatched) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_ef4e7d/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_ef4e7d/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/analog/resistor/sparkfun/spar_ef4e7d/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_ef4e7d_b15](../../navigation/functional_block/analog/resistor/sparkfun/spar_ef4e7d_b15/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B16 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/analog/transistor/sparkfun/spar_ef4e7d/README.md) | Q1 1A/60V/500mΩ (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/clock/resonator/sparkfun/spar_ef4e7d/README.md) | Y1 16MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/connector/header/sparkfun/spar_ef4e7d/README.md) | JP13 AD (unmatched) |
| [B20 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ef4e7d_b20](../../navigation/functional_block/connector/header/sparkfun/spar_ef4e7d_b20/README.md) | JP11 IOL (unmatched) |
| [B21 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ef4e7d_b21](../../navigation/functional_block/connector/header/sparkfun/spar_ef4e7d_b21/README.md) | JP10 JP10 (unmatched) |
| [B22 · I²C access + SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ef4e7d_b22](../../navigation/functional_block/connector/header/sparkfun/spar_ef4e7d_b22/README.md) | JP2 M10SMD_COMBO (unmatched) |
| [B23 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/connector/power/sparkfun/spar_ef4e7d/README.md) | J3 POWER_JACKSUPER_BOMB_DIGITY (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_ef4e7d/README.md) | F1 6V/0.5A (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d/README.md) | TP1 TP-3x5 (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b33](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b33/README.md) | TP2 TP-3x5 (unmatched) |
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b34](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b34/README.md) | TP3 TP-3x5 (unmatched) |
| [B35 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b35](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b35/README.md) | TP4 TP-3x5 (unmatched) |
| [B36 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b36](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b36/README.md) | TP5 TP-3x5 (unmatched) |
| [B37 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b37](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b37/README.md) | TP6 TP-3x5 (unmatched) |
| [B38 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b38](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b38/README.md) | VP_0 VPDEV0 (unmatched) |
| [B39 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b38](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b38/README.md) | VP_1 VPDEV0 (unmatched) |
| [B40 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_10 VPDEV0 (unmatched) |
| [B41 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_11 VPDEV0 (unmatched) |
| [B42 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_12 VPDEV0 (unmatched) |
| [B43 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_13 VPDEV0 (unmatched) |
| [B44 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_14 VPDEV0 (unmatched) |
| [B45 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_15 VPDEV0 (unmatched) |
| [B46 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_16 VPDEV0 (unmatched) |
| [B47 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_17 VPDEV0 (unmatched) |
| [B48 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_18 VPDEV0 (unmatched) |
| [B49 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_19 VPDEV0 (unmatched) |
| [B50 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b38](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b38/README.md) | VP_2 VPDEV0 (unmatched) |
| [B51 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_20 VPDEV0 (unmatched) |
| [B52 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_21 VPDEV0 (unmatched) |
| [B53 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_22 VPDEV0 (unmatched) |
| [B54 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b38](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b38/README.md) | VP_3 VPDEV0 (unmatched) |
| [B55 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_4 VPDEV0 (unmatched) |
| [B56 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_5 VPDEV0 (unmatched) |
| [B57 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_6 VPDEV0 (unmatched) |
| [B58 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_7 VPDEV0 (unmatched) |
| [B59 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_8 VPDEV0 (unmatched) |
| [B60 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_ef4e7d_b40](../../navigation/functional_block/test/contact/sparkfun/spar_ef4e7d_b40/README.md) | VP_9 VPDEV0 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP13 and JP2 share I2C. JP2 includes SPI, JP11 has UART and J2 exposes ISP. J3 INSERT controls Q1 USB supply selection. The VP lands are tied to power or ground. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

60 blocks · 253 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U4 ATMEGA328P_TQFP |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B20) | UART serial | Connect serial transmit and receive lines · Exposes IO2, IO3, IO4, IO5, IO6, IO7, RX-I and more · connects to U4 ATMEGA328P_TQFP |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Control and status | Use the control or status pins · Exposes 3.3V, 5V, GND, RESET, VIN · connects to S1 RESET / C8 0.1uF |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | I²C access + SPI access | Exposes AD4/SDA, AD5/SCL, AREF, GND, IO8, IO9, MISO and more · connects to U4 ATMEGA328P_TQFP / J2 ICSP |
<!-- catalogue-blocks:end -->
