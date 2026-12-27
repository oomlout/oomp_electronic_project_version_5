# Adafruit 128x64 OLED FeatherWing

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

OOMP matched **16 of 26 eligible references (61.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C6, C7 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6, R8 | 3 | [`electronic_resistor_0603_12000_ohm`](https://oom.lt/electronic_resistor_0603_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R7 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC5 | APX803 | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_1007 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| OLED1 | OLED_128X64_SH1107 | QT1107P11A | Component family was inferred, but package size was not. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW3 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW4 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | FAN5331SX | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-OLED-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [i2c](../../navigation/board_pattern/display_shield/i2c/README.md) / [adafruit](../../navigation/board_pattern/display_shield/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 128x64 OLED Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/programming/reset/adafruit/adaf_b35e43/README.md) | IC5 APX803 (unmatched) · [R2 12K](https://oom.lt/electronic_resistor_0603_12000_ohm) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · OLED bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [sh1107](../../navigation/functional_block/display/panel/sh1107/README.md) / [adafruit](../../navigation/functional_block/display/panel/sh1107/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/display/panel/sh1107/adafruit/adaf_b35e43/README.md) | OLED1 OLED_128X64_SH1107 (unmatched) · [R3 680K](https://oom.lt/electronic_resistor_0603_680000_ohm) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · OLED boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [adafruit](../../navigation/functional_block/power_supply/switching_converter/boost/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/power_supply/switching_converter/boost/adafruit/adaf_b35e43/README.md) | U1 FAN5331SX (unmatched) · L1 10uH (unmatched) · [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [R5 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R6 12K](https://oom.lt/electronic_resistor_0603_12000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b078c7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b078c7/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e5aa26](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e5aa26/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_db9d54/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B9 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/connector/feather/adafruit/adaf_b35e43/README.md) | MS1 FEATHERWING_NODIM (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_b35e43/README.md) | [R4 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b35e43/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b35e43_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b35e43_b7/README.md) | [R8 12K](https://oom.lt/electronic_resistor_0603_12000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/configuration/strap/adafruit/adaf_b35e43/README.md) | ADDR0 SOLDERJUMPER (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b35e43](../../navigation/functional_block/input/switch/adafruit/adaf_b35e43/README.md) | SW1 KMR2 (unmatched) |
| [B11 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b35e43_b11](../../navigation/functional_block/input/switch/adafruit/adaf_b35e43_b11/README.md) | SW2 KMR2 (unmatched) |
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b35e43_b12](../../navigation/functional_block/input/switch/adafruit/adaf_b35e43_b12/README.md) | SW3 KMR2 (unmatched) |
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b35e43_b13](../../navigation/functional_block/input/switch/adafruit/adaf_b35e43_b13/README.md) | SW4 KMR2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 boosts 3.3V to the panel rail. Check the DC/SA0 address link and OLED reset before use. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 109 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B9) | Feather OLED control | SCL and SDA serve the OLED. H, I and J carry switch signals alongside reset. |
<!-- catalogue-blocks:end -->
