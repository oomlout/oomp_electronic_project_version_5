# Adafruit 2.13in eInk Bonnet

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

OOMP matched **18 of 27 eligible references (66.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C15, C21 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C6, C16, C22, C23, C24 | 8 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R5, R6 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_0_47_ohm`](https://oom.lt/electronic_resistor_0805_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D3 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| EINK1 | EINK_24PIN_213IN | EINK_213IN_104X212 | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| RPI2 | RASPBERRYPI_BPLUS_SMT_NODIM | PI_BONNET_SMT_NODIM | PCB pad count or mounting type conflicts with the inferred part. |
| SW3 | SWITCH_PUSHBUTTON_3.5X6MM | TACTILE_3X6MM | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_PUSHBUTTON_3.5X6MM | TACTILE_3X6MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-2-13in-eInk-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_13in_e_ink_bonnet_pcb_adafruit_2_13in_e_ink_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 2.13in e Ink Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Analog](#analog-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · E-paper bias pins](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [eink](../../navigation/functional_block/display/eink/README.md) / [adafruit](../../navigation/functional_block/display/eink/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/display/eink/adafruit/adaf_480f35/README.md) | EINK1 EINK_24PIN_213IN (unmatched) · [C16 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C24 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 1uF/10V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Gate rail converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [adafruit](../../navigation/functional_block/power_supply/display_bias/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/power_supply/display_bias/adafruit/adaf_480f35/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D3 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C3 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 4.7uF/25V](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) · [R4 0.47ohm](https://oom.lt/electronic_resistor_0805_0_47_ohm) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0ab7f0/README.md) | [C1 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0ab7f0](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0ab7f0/README.md) | [C15 10uF/10V+](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_322084](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_322084/README.md) | [C21 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_480f35/README.md) | [CONN2 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B7 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_480f35/README.md) | RPI2 RASPBERRYPI_BPLUS_SMT_NODIM (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_480f35/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_480f35_b5](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_480f35_b5/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_480f35_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_480f35_b6/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/input/switch/adafruit/adaf_480f35/README.md) | SW3 SWITCH_PUSHBUTTON_3.5X6MM (unmatched) |
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_480f35_b9](../../navigation/functional_block/input/switch/adafruit/adaf_480f35_b9/README.md) | SW4 SWITCH_PUSHBUTTON_3.5X6MM (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480f35&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_480f35](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_480f35/README.md) | [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q5 switches L1 under GDR control. RESE returns via R4. CS is pulled high and BUSY returns to the Pi.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 118 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI2](oomp_normalized/presentation/functional_blocks.html#B7) | Pi e-paper interface | MOSI and SCLK reach the display with CS, DC, RESET and BUSY. No MISO is assigned. |
<!-- catalogue-blocks:end -->
