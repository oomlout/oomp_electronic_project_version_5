# Hardware/RedFive

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_v_red_five_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **51 of 80 eligible references (63.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 92 other references. The PCB contains 138 footprints. The last render placed 43 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C8, C11, C13, C30 | 7 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C10, C12, C14, C17, C18, C19, C20, C21, C22, C23, C24, C25, C26, C27, C28, C29 | 18 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C16 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D5 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED3 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R9, R10, R21, R22 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5, R6, R7, R20 | 5 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R18, R19 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| C15 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 1A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | 24V | 0603 | The component value could not be normalized into an OOMP ID. |
| D4 | 24V | 0603 | The component value could not be normalized into an OOMP ID. |
| F1 | 6V 0.5A | 0805 | No supported OOMP component family could be inferred. |
| I2C0 | JUMPER-SMT_3_NO_NO-SILK | SMT-JUMPER_3_NO_NO-SILK | No supported OOMP component family could be inferred. |
| IC3 | LM1117 | SOT223-ALT1 | No supported OOMP component family could be inferred. |
| J2 | USB Female Type C Connector | USB-C-16P | Component family was inferred, but package size was not. |
| J3 | POWER_JACKSUPER_BOMB_DIGITY | POWER_JACK_SMD_OVERPASTE_SUPER_BOMB_DIGITY | No supported OOMP component family could be inferred. |
| J4 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J5 | CORTEX_JTAG_DEBUG_PTH_NS | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| JP1 | JUMPER-SMT_2_NO_NO-SILK | SMT-JUMPER_2_NO_NO-SILK | No supported OOMP component family could be inferred. |
| JP2 | — | 1X10_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP10 | — | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP11 | JP11 | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP13 | — | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 1.1A/60V/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| R14 | 715 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 240 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| U2 | AP2127K-1.8V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | FE310 | QFN-48-.4MMPITCH | No supported OOMP component family could be inferred. |
| U5 | 32MBit | SO08 | No supported OOMP component family could be inferred. |
| U6 | MK22FN128VLH10 | LQFP-64 | No supported OOMP component family could be inferred. |
| Y1 | 32.768KHZ | CRYSTAL-SMD-2X1.2MM | Component family was inferred, but package size was not. |
| Y2 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Red_V)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_v_red_five_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Red Five modules">](oomp_normalized/presentation/module_square.svg)

[Memory](#memory-blocks) | [Programming](#programming-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 32 Mbit QSPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/memory/flash/sparkfun/spar_a80b4f/README.md) | U5 32MBit (unmatched) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MK22FN128VLH10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_controller](../../navigation/functional_block/programming/debug_controller/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_controller/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/programming/debug_controller/sparkfun/spar_a80b4f/README.md) | U6 MK22FN128VLH10 (unmatched) · [R20 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B56 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_eaa3a9/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · USB C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/connector/usb/sparkfun/spar_f86e88/README.md) | [J2 USB Female Type C Connector](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) · [R18 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R19 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B5 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_f86e88/README.md) | J4 QWIIC (unmatched) · JP13 CONN_06SMD-STRAIGHT-COMBO-FEMALE (unmatched) · JP2 CONN_10SMD_COMBO-FEMALE (unmatched) |
| [B28 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [sparkfun](../../navigation/functional_block/connector/barrel/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/connector/barrel/sparkfun/spar_f86e88/README.md) | J3 POWER_JACKSUPER_BOMB_DIGITY (unmatched) |
| [B29 · Power and wake](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/connector/header/sparkfun/spar_f86e88/README.md) | JP10 CONN_08SMD-COMBO-FEMALE (unmatched) |
| [B30 · FE310 JTAG](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f86e88_b30](../../navigation/functional_block/connector/header/sparkfun/spar_f86e88_b30/README.md) | J5 CORTEX_JTAG_DEBUG_PTH_NS (unmatched) |
| [B31 · GPIO and serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f86e88_b31](../../navigation/functional_block/connector/header/sparkfun/spar_f86e88_b31/README.md) | JP11 JP11 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 5V supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm1117](../../navigation/functional_block/power_supply/linear_regulator/lm1117/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/lm1117/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/power_supply/linear_regulator/lm1117/sparkfun/spar_f86e88/README.md) | IC3 LM1117 (unmatched) · [R14 715](https://oom.lt/electronic_resistor_0603_715_ohm) (candidate) · [R15 240](https://oom.lt/electronic_resistor_0603_240_ohm) (candidate) · C5 47uF (unmatched) |
| [B12 · AP2112-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/power_supply/linear_regulator/ap2112/sparkfun/spar_f86e88/README.md) | [U3 AP2112-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C16 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B13 · AP2127K-1.8V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2127/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/power_supply/linear_regulator/ap2127/sparkfun/spar_f86e88/README.md) | U2 AP2127K-1.8V (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ef4e7d/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C17 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B38 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C19 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B39 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B40 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C20 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B41 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C21 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B42 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B43 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a80b4f/README.md) | [C23 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B44 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a80b4f/README.md) | [C24 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B45 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C27 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B46 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C28 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C29 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B48 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f86e88/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B49 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a80b4f_b41](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a80b4f_b41/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B50 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B51 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B52 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C30 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B53 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B54 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B55 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_f86e88/README.md) | [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_NO_NO-SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/indicator/activity/sparkfun/spar_f86e88/README.md) | [LED1 BLUE](https://oom.lt/electronic_led_1206_blue) · [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f86e88_b8](../../navigation/functional_block/indicator/activity/sparkfun/spar_f86e88_b8/README.md) | [D5 GREEN](https://oom.lt/electronic_led_1206_green) · [R21 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B9 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/indicator/status/power/sparkfun/spar_f86e88/README.md) | [LED2 RED](https://oom.lt/electronic_led_1206_red) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f86e88_b10](../../navigation/functional_block/indicator/activity/sparkfun/spar_f86e88_b10/README.md) | [LED3 Yellow](https://oom.lt/electronic_led_1206_yellow) · [R22 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · FE310](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [fe310](../../navigation/functional_block/controller/microcontroller/fe310/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/fe310/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/controller/microcontroller/fe310/sparkfun/spar_f86e88/README.md) | U4 FE310 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_e175ef_b12](../../navigation/functional_block/analog/capacitor/sparkfun/spar_e175ef_b12/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/analog/capacitor/sparkfun/spar_a80b4f/README.md) | [C25 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/analog/capacitor/sparkfun/spar_a80b4f/README.md) | [C26 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_e175ef_b15](../../navigation/functional_block/analog/capacitor/sparkfun/spar_e175ef_b15/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_e175ef](../../navigation/functional_block/analog/diode/sparkfun/spar_e175ef/README.md) | D1 1A/40V/500mV (unmatched) |
| [B19 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/analog/diode/sparkfun/spar_a80b4f/README.md) | D2 24V (unmatched) |
| [B20 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_a80b4f_b19](../../navigation/functional_block/analog/diode/sparkfun/spar_a80b4f_b19/README.md) | D4 24V (unmatched) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_a80b4f/README.md) | [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_a80b4f_b22](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_a80b4f_b22/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_ef4e7d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_ef4e7d/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B24 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_e175ef](../../navigation/functional_block/analog/transistor/sparkfun/spar_e175ef/README.md) | Q1 1.1A/60V/600mΩ (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Oscillator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [sparkfun](../../navigation/functional_block/clock/oscillator/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/clock/oscillator/sparkfun/spar_a80b4f/README.md) | Y1 32.768KHZ (unmatched) |
| [B26 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_a80b4f](../../navigation/functional_block/clock/resonator/sparkfun/spar_a80b4f/README.md) | Y2 16MHz (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/configuration/strap/sparkfun/spar_f86e88/README.md) | JP1 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/input/switch/sparkfun/spar_f86e88/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL (unmatched) |
| [B33 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_f86e88_b33](../../navigation/functional_block/input/switch/sparkfun/spar_f86e88_b33/README.md) | S2 MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B57 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_f86e88/README.md) | F1 6V 0.5A (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B58 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_f86e88](../../navigation/functional_block/test/contact/sparkfun/spar_f86e88/README.md) | TP8 TEST-POINT3 (unmatched) |
| [B59 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/test/contact/sparkfun/spar_426b34/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B60 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_f86e88_b60](../../navigation/functional_block/test/contact/sparkfun/spar_f86e88_b60/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B61 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_079796](../../navigation/functional_block/test/contact/sparkfun/spar_079796/README.md) | TP3 TEST-POINT3X5 (unmatched) |
| [B62 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_f86e88_b62](../../navigation/functional_block/test/contact/sparkfun/spar_f86e88_b62/README.md) | TP4 TEST-POINT3X5 (unmatched) |
| [B63 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_f86e88_b63](../../navigation/functional_block/test/contact/sparkfun/spar_f86e88_b63/README.md) | TP5 TEST-POINT3X5 (unmatched) |
| [B64 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_f86e88_b64](../../navigation/functional_block/test/contact/sparkfun/spar_f86e88_b64/README.md) | TP6 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 3A and 3B are unassigned in both originals. Preserve separate unused JP13 pads. J5 is a JTAG row. FE310 uses QSPI separately from expansion SPI. MK22FN128VLH10 links USB to the serial and debug paths. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

64 blocks · 363 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B5) | GPIO and I2C | IO9-11 and SCL/SDA connect to U4. Pin 1 and the extra isolated PCB lands have no assigned signal. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | SPI and I2C | Paired lands for FE310 IO0-2, SCL/SDA, SPI clock and data and ground. Both position 3 lands are unassigned. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B29) | Power and wake | Paired VIN, 3.3V, 5V, reset, wake and return contacts reach supply stages and FE310. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B30) | FE310 JTAG | TCK, TDI, TDO, TMS and reset reach the FE310 and U6 with 3.3V and ground. One unused contact. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B31) | GPIO and serial | Paired contacts expose FE310 IO18-23 and RXI/TXO shared with U6. |
<!-- catalogue-blocks:end -->
