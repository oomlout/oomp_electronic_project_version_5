# Hardware/ESP32-Function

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

OOMP matched **17 of 25 eligible references (68.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R17, R18 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD_FUNCTION_STANDARD | M.2-CARD-E-22_FUNCTION_STANDARD | No supported OOMP component family could be inferred. |
| J3 | USB_C_2-LAYER_PADS | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| Q2 | MBT3904DW1T1 | SC70-6 | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | EEPROM | SO08 | No supported OOMP component family could be inferred. |
| U2 | ESP-WROOM-3232D-NARROW | ESP-WROOM-32D-NARROW | No supported OOMP component family could be inferred. |
| U4 | CP210X | QFN24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_WiFi_Function_Board_ESP32)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/micromod/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ESP32 Function modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-C CC bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/spar_49ad4d/README.md) | [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R4 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_49ad4d/README.md) | [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP2 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |
| [B8 · Cp2102](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/cp2102/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/communication/usb_uart/cp2102/sparkfun/spar_49ad4d/README.md) | U4 CP210X (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Auto boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/programming/boot/sparkfun/spar_49ad4d/README.md) | Q2 MBT3904DW1T1 (unmatched) · [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R18 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · S1 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) · S2 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B14 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_49ad4d/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · VBUS detect](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [sparkfun](../../navigation/functional_block/power_supply/voltage_sense/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/power_supply/voltage_sense/sparkfun/spar_49ad4d/README.md) | [R5 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [R6 33k](https://oom.lt/electronic_resistor_0603_33000_ohm) |
| [B7 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_92a57e](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_92a57e/README.md) | [U3 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_f4b591](../../navigation/functional_block/indicator/status/power/sparkfun/spar_f4b591/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ESP-WROOM-3232D-NARROW](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [esp32](../../navigation/functional_block/controller/module/esp32/README.md) / [sparkfun](../../navigation/functional_block/controller/module/esp32/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/controller/module/esp32/sparkfun/spar_49ad4d/README.md) | U2 ESP-WROOM-3232D-NARROW (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Enable bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable_bias/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/configuration/enable_bias/sparkfun/spar_49ad4d/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Micromod](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [sparkfun](../../navigation/functional_block/connector/micromod/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/connector/micromod/sparkfun/spar_49ad4d/README.md) | J1 MICROMOD_FUNCTION_STANDARD (unmatched) |
| [B11 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/connector/usb/sparkfun/spar_49ad4d/README.md) | [J3 USB_C_2-LAYER_PADS](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Eeprom](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [sparkfun](../../navigation/functional_block/memory/eeprom/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/memory/eeprom/sparkfun/spar_49ad4d/README.md) | U1 EEPROM (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_49ad4d](../../navigation/functional_block/test/contact/sparkfun/spar_49ad4d/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 exposes 16/RX and 17/TX plus I2C and address lines to U1. The USB bridge uses the other UART. S1 takes GPIO0 low, S2 takes CHIP_PU low. USB VBUS is sensed separately from VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 181 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
