# Hardware/Pi_Block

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

OOMP matched **23 of 37 eligible references (62.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6, C7, C11 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12, C13 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat20j`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R9 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R11 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_120000_ohm`](https://oom.lt/electronic_resistor_0603_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 9.0pF | 0603-CAP | The exact normalized component is not present in the OOMP parts directory. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | RASPBERRYPI-GPIOPTH | 2X13-SHROUDED | No supported OOMP component family could be inferred. |
| JP3 | USB_MICROB | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| L1 | 1.0uH | INDUCTOR-SRP4020 | Component family was inferred, but package size was not. |
| Q1 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | POWER | TACTILE_SWITCH-SMD-RIGHT-ANGLE | No supported OOMP component family could be inferred. |
| U1 | PCA9306 | PCA9306DC-1_1 | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U3 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |
| U4 | TPS62065 | WSON-8-PAD | No supported OOMP component family could be inferred. |
| U5 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U6 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |
| U7 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_Pi_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_pi_block_pi_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [sparkfun](../../navigation/board_pattern/adapter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Pi Block modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Input](#input-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TPS62065](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62065](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/sparkfun/spar_63581b/README.md) | U4 TPS62065 (unmatched) · L1 1.0uH (unmatched) · [R7 680k](https://oom.lt/electronic_resistor_0603_680000_ohm) · [R8 120k](https://oom.lt/electronic_resistor_0603_120000_ohm) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C9 9.0pF](https://oom.lt/electronic_capacitor_0603_9_pico_farad) (candidate) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B6 · MIC5219 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/spar_63581b/README.md) | U5 MIC5219 3.3V (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4eaf0d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4eaf0d/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_63581b/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_63581b/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4eaf0d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4eaf0d/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_63581b/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4eaf0d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4eaf0d/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_3bf145_b49](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_3bf145_b49/README.md) | [C12 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_63581b_b26](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_63581b_b26/README.md) | [C13 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power button](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/input/switch/sparkfun/spar_63581b/README.md) | S1 POWER (unmatched) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R10 220](https://oom.lt/electronic_resistor_0603_220_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_63581b/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_63581b_b5](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_63581b_b5/README.md) | R4 DNP (unmatched) · R5 DNP (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/indicator/activity/sparkfun/spar_63581b/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/analog/diode/sparkfun/spar_63581b/README.md) | [D1 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_63581b/README.md) | [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_63581b_b9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_63581b_b9/README.md) | [R3 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) |
| [B10 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/analog/transistor/sparkfun/spar_63581b/README.md) | Q1 200mA/50V (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/configuration/strap/sparkfun/spar_63581b/README.md) | SJ1 JUMPER-PAD-2-NOYES_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | U3 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B13 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
| [B14 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [sparkfun](../../navigation/functional_block/connector/host/raspberry_pi/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/connector/host/raspberry_pi/sparkfun/spar_63581b/README.md) | JP1 RASPBERRYPI-GPIOPTH (unmatched) |
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/connector/usb/sparkfun/spar_63581b/README.md) | JP3 USB_MICROB (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Pca9306](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/spar_63581b/README.md) | U1 PCA9306 (unmatched) |
| [B17 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_63581b/README.md) | U6 TXB0108 (unmatched) |
| [B18 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_63581b_b18](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_63581b_b18/README.md) | U7 TXB0108 (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_63581b/README.md) | F1 PTCSMD (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_63581b](../../navigation/functional_block/test/contact/sparkfun/spar_63581b/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 is a 26-contact Pi-style port. U1 passes I2C with optional high-side pulls. R4/R5 marked DNP. U6 and U7 translate the other GPIO, SPI and UART signals. JP3 supplies power only.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 297 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B12) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. SPI2, UART1, GPIO and I2C1 translate to JP1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Pi expansion | U1 carries HV_SCL/SDA. U7 carries SPI with CE0/1 and RXI/TXO. U6 drives GPIO. 3.3V_LOCAL, 5V and ground reach the row. |
<!-- catalogue-blocks:end -->
