# Hardware/Pioneer_Kit_Shield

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

OOMP matched **22 of 34 eligible references (64.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP4, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_180000_ohm`](https://oom.lt/electronic_resistor_0603_180000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_820000_ohm`](https://oom.lt/electronic_resistor_0603_820000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| JP8 | XBEESMD | XBEE-SMD | No supported OOMP component family could be inferred. |
| JP9 | JUMPER-SMT_3_1-NC_PASTE_SILK | SMT-JUMPER_3_1-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| L1 | 1uH | INDUCTOR-SRP4020 | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | USD-SOCKETNEW | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |
| U3 | 74HC4050 | SO16 | No supported OOMP component family could be inferred. |
| U4 | PCA9306 | PCA9306DC | No supported OOMP component family could be inferred. |
| U5 | TPS62065 | WSON-8-PAD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pioneer_IoT_Kit_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [sparkfun](../../navigation/board_pattern/shield/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Pioneer Kit Shield modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Qwiic translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/spar_0cf8dd/README.md) | U4 PCA9306 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) · JP9 JUMPER-SMT_3_1-NC_PASTE_SILK (unmatched) |
| [B16 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/74hc4050/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/level_translation/integrated/74hc4050/sparkfun/spar_0cf8dd/README.md) | U3 74HC4050 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · TPS62065 supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62065](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/sparkfun/spar_0cf8dd/README.md) | U5 TPS62065 (unmatched) · L1 1uH (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C7 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [R8 180k](https://oom.lt/electronic_resistor_0603_180000_ohm) · [R9 820k](https://oom.lt/electronic_resistor_0603_820000_ohm) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c686ca_b16](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c686ca_b16/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c686ca_b16](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c686ca_b16/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c686ca_b16](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c686ca_b16/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_0cf8dd/README.md) | [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) (candidate) |
| [B7 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/connector/arduino/sparkfun/spar_0cf8dd/README.md) | U2 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK (unmatched) |
| [B8 · Analog row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5abc24_b6](../../navigation/functional_block/connector/header/sparkfun/spar_5abc24_b6/README.md) | [JP6 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B9 · Digital and UART](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7dd06_b13](../../navigation/functional_block/connector/header/sparkfun/spar_d7dd06_b13/README.md) | [JP4 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B10 · Host power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/connector/header/sparkfun/spar_85d77b/README.md) | [JP7 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B11 · SPI and I2C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/connector/header/sparkfun/spar_0cf8dd/README.md) | [JP5 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B12 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/connector/usb/sparkfun/spar_0cf8dd/README.md) | J1 AMP FCI 10103594-0001LF (unmatched) |
| [B13 · Xbee](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [xbee](../../navigation/functional_block/connector/xbee/README.md) / [sparkfun](../../navigation/functional_block/connector/xbee/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/connector/xbee/sparkfun/spar_0cf8dd/README.md) | JP8 XBEESMD (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_b7dc4d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_b7dc4d/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/indicator/activity/sparkfun/spar_0cf8dd/README.md) | [LED2 RED](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/analog/diode/sparkfun/spar_0cf8dd/README.md) | D1 3A/40V/500mV (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/input/switch/sparkfun/spar_0cf8dd/README.md) | S1 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_0cf8dd_b15](../../navigation/functional_block/input/switch/sparkfun/spar_0cf8dd_b15/README.md) | S2 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/memory/removable/sparkfun/spar_0cf8dd/README.md) | U1 USD-SOCKETNEW (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_0cf8dd](../../navigation/functional_block/test/contact/sparkfun/spar_0cf8dd/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_0cf8dd_b22](../../navigation/functional_block/test/contact/sparkfun/spar_0cf8dd_b22/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_0cf8dd_b23](../../navigation/functional_block/test/contact/sparkfun/spar_0cf8dd_b23/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers card select, data in, clock and XBee TX_LV. MISO and RX return directly. JP9 selects host-side I2C bias. J1 powers the U5 stage without data.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 199 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino shield | U2 connects host SPI to U1 via U3, UART to JP8 and I2C via U4 to J2. Analog, GPIO, reset and supplies reach JP4-7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | Analog row | A0 through A5 pass directly to U2. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Digital and UART | D2-7 and RX/TX meet U2. S1 grounds D7. TX reaches JP8 via U3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Host power | U2 VIN, IOREF, 5V, 3.3V, reset and returns plus an NC label. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | SPI and I2C | U2 card lines include CS, CD, MOSI, MISO and SCK. SCL/SDA reach U4. Also exposes AREF, ground and D9 at S2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | XBee socket rows | DIN takes TX_LV from U3. DOUT reaches host RX. DIO5 drives LED2 and U5 supplies VCC. |
<!-- catalogue-blocks:end -->
