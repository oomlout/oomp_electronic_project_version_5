# Hardware/SparkFun_MicroMod_Input_and_Display_Carrier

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

OOMP matched **28 of 53 eligible references (52.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 93 other references. The PCB contains 107 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C6, C7, C12 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C13 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R9, R10 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R13 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_1206_10_ohm`](https://oom.lt/electronic_resistor_1206_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D4 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D5 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D6 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D7 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| D8 | APA102-5050 | APA102-5050 | The component value could not be normalized into an OOMP ID. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| H5 | STAND-OFF | STAND-OFF-REFLOW-M2.5 | No supported OOMP component family could be inferred. |
| J1 | MICROMOD-2222-C | M.2-CONNECTOR-E | No supported OOMP component family could be inferred. |
| J2 | MICRO-SD | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| J3 | USB-C_Prog | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J5 | 2.4" TFT | FPC05040-17204 | No supported OOMP component family could be inferred. |
| J7 | CORTEX_JTAG_DEBUG | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| LS1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 1.1A/600mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | BOOT | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S3 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S4 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S6 | Joystick | JOYSTICK_MINI | No supported OOMP component family could be inferred. |
| U2 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| U5 | AP7361C-33FGE | UDFN-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Input_and_Display_Carrier)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [spi](../../navigation/board_pattern/display/spi/README.md) / [sparkfun](../../navigation/board_pattern/display/spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Micro Mod Input and Display Carrier modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Display](#display-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buzzer drive](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/audio/buzzer/sparkfun/spar_eaa3a9/README.md) | LS1 Buzzer (unmatched) · Q2 600mA/40V (unmatched) · [R13 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight drive](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [backlight](../../navigation/functional_block/display/backlight/README.md) / [sparkfun](../../navigation/functional_block/display/backlight/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/display/backlight/sparkfun/spar_eaa3a9/README.md) | Q1 1.1A/600mΩ (unmatched) · [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R12 10](https://oom.lt/electronic_resistor_1206_10_ohm) |
| [B9 · 2.4" TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [tft](../../navigation/functional_block/display/panel/tft/README.md) / [sparkfun](../../navigation/functional_block/display/panel/tft/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/display/panel/tft/sparkfun/spar_eaa3a9/README.md) | J5 2.4" TFT (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · APA102 chain](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eaa3a9/README.md) | D3 APA102-5050 (unmatched) · D4 APA102-5050 (unmatched) · D5 APA102-5050 (unmatched) · D6 APA102-5050 (unmatched) · D7 APA102-5050 (unmatched) · D8 APA102-5050 (unmatched) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/indicator/status/power/sparkfun/spar_eaa3a9/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP7361C-33FGE](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7361c](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/sparkfun/spar_eaa3a9/README.md) | U5 AP7361C-33FGE (unmatched) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [D1 3.3V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) · UNK3V3_EN0 JUMPER-SMT_2_NO_SILK (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1452b7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1452b7/README.md) | [C13 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c7b93c](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c7b93c/README.md) | [C5 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_114d07](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_114d07/README.md) | [J6 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) (candidate) |
| [B16 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [sparkfun](../../navigation/functional_block/connector/electrical_standoff/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/connector/electrical_standoff/sparkfun/spar_eaa3a9/README.md) | H5 STAND-OFF (unmatched) |
| [B17 · Host signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/connector/header/sparkfun/spar_eaa3a9/README.md) | [J8 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B18 · Swd](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [swd](../../navigation/functional_block/connector/header/swd/README.md) / [sparkfun](../../navigation/functional_block/connector/header/swd/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/connector/header/swd/sparkfun/spar_eaa3a9/README.md) | J7 CORTEX_JTAG_DEBUG (unmatched) |
| [B19 · Micromod](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [sparkfun](../../navigation/functional_block/connector/micromod/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/connector/micromod/sparkfun/spar_eaa3a9/README.md) | J1 MICROMOD-2222-C (unmatched) |
| [B20 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/connector/usb/sparkfun/spar_eaa3a9/README.md) | [J3 USB-C_Prog](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_eaa3a9/README.md) | [R7 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R8 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · ATTINY84](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_eaa3a9/README.md) | U2 ATTINY84 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eaa3a9/README.md) | [R10 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eaa3a9_b11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eaa3a9_b11/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eaa3a9_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eaa3a9_b12/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eaa3a9_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eaa3a9_b13/README.md) | [R1 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eaa3a9_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eaa3a9_b14/README.md) | [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_2ba73a_b30](../../navigation/functional_block/configuration/strap/sparkfun/spar_2ba73a_b30/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8a289e](../../navigation/functional_block/input/switch/sparkfun/spar_8a289e/README.md) | S6 Joystick (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8a289e_b21](../../navigation/functional_block/input/switch/sparkfun/spar_8a289e_b21/README.md) | S3 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B23 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_8a289e_b22](../../navigation/functional_block/input/switch/sparkfun/spar_8a289e_b22/README.md) | S4 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/memory/removable/sparkfun/spar_eaa3a9/README.md) | J2 MICRO-SD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/programming/boot/sparkfun/spar_eaa3a9/README.md) | S2 BOOT (unmatched) |
| [B30 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_b48389](../../navigation/functional_block/programming/reset/sparkfun/spar_b48389/README.md) | S1 Reset (unmatched) |
| [B31 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_eaa3a9/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B32 · Test points](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [test_points](../../navigation/functional_block/programming/test_points/README.md) / [sparkfun](../../navigation/functional_block/programming/test_points/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/programming/test_points/sparkfun/spar_eaa3a9/README.md) | J4 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_2ba73a](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_2ba73a/README.md) | F2 6V/2A (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eaa3a9&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_eaa3a9](../../navigation/functional_block/test/contact/sparkfun/spar_eaa3a9/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3 shield lands have no original signal. J1 M.2 connects SPI to J2/J5. U2 ATTINY84 reads buttons and shares SCL/SDA with the J4 programming pads. BYP can bridge F2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 296 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B17) | Host signals | RX1/TX1, A0/A1 and CAN-RX/TX reach J1 with V_USB, 3.3V and ground. CAN pins are logic, without a transceiver. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | SWD programming | Access MicroMod J1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D3](oomp_normalized/presentation/functional_blocks.html#B3) → [D4](oomp_normalized/presentation/functional_blocks.html#B3) → [D5](oomp_normalized/presentation/functional_blocks.html#B3) → [D6](oomp_normalized/presentation/functional_blocks.html#B3) → [D7](oomp_normalized/presentation/functional_blocks.html#B3) → [D8](oomp_normalized/presentation/functional_blocks.html#B3)

Input side · J1.42

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
