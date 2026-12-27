# Adafruit E-Ink Bonnet for Raspberry Pi rev B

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

OOMP matched **25 of 40 eligible references (62.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 80 other references. The PCB contains 85 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C7, C15 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6, C8, C16, C22, C23, C24 | 8 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_0_47_ohm`](https://oom.lt/electronic_resistor_0603_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| D3 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| E$1 | — | THINKINK_1.25IN | No supported OOMP component family could be inferred. |
| EINK1 | EINK_24PIN_CONNECTOR | EINK_24PIN | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | 3 ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SPKR0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| SW1 | EVQQ | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| SW2 | EVQQ | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| SW3 | SPDT_VERT | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| U1 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |
| X1 | JST PH 3P | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-E-Ink-Bonnet-for-Raspberry-Pi-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit E Ink Bonnet for Raspberry Pi modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Audio](#audio-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Analog](#analog-blocks) | [Input](#input-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · E-paper bias pins](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [eink](../../navigation/functional_block/display/eink/README.md) / [adafruit](../../navigation/functional_block/display/eink/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/display/eink/adafruit/adaf_0b993b/README.md) | EINK1 EINK_24PIN_CONNECTOR (unmatched) · [C16 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C24 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Gate rail converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [adafruit](../../navigation/functional_block/power_supply/display_bias/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/power_supply/display_bias/adafruit/adaf_0b993b/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D3 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C5 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C7 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R1 3 ohm](https://oom.lt/electronic_resistor_0603_3_ohm) (candidate) · [R6 0.47ohm](https://oom.lt/electronic_resistor_0603_0_47_ohm) · SW3 SPDT_VERT (unmatched) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7cf135](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7cf135/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6e5095](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6e5095/README.md) | [C15 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²S amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/audio/amplifier/adafruit/adaf_0b993b/README.md) | U1 MAX98357A (unmatched) · [R4 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · GAIN0 SOLDERJUMPERCLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_0b993b/README.md) | [CONN2 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/connector/contact/adafruit/adaf_0b993b/README.md) | X1 JST PH 3P (unmatched) |
| [B10 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/connector/header/adafruit/adaf_0b993b/README.md) | [JP1 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B11 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0b993b_b11](../../navigation/functional_block/connector/header/adafruit/adaf_0b993b_b11/README.md) | [JP2 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B12 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_0b993b_b12](../../navigation/functional_block/connector/header/adafruit/adaf_0b993b_b12/README.md) | [JP3 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B13 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_0b993b/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |
| [B14 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_2e5374](../../navigation/functional_block/connector/terminal/adafruit/adaf_2e5374/README.md) | SPKR0 3.5mm (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_0b993b/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0b993b/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0b993b_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0b993b_b7/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/analog/resistor/adafruit/adaf_0b993b/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_8277b4](../../navigation/functional_block/input/switch/adafruit/adaf_8277b4/README.md) | SW1 EVQQ (unmatched) |
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_0b993b](../../navigation/functional_block/input/switch/adafruit/adaf_0b993b/README.md) | SW2 EVQQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R5 joins MOSI and MISO. SW3 selects the RESE branch. BCLK and LRCLK feed U1, whose VO pair reaches SPKR0.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 239 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B4) | Pi expansion | EPD controls and SPI share this row with BCLK/LRCLK/DIN, SCL/SDA, RXD/TXD and GPIO. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Power rails | Shared contacts on +5V. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Power rails | Shared contacts on 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Ground access | Shared contacts on GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi e-paper and audio I/O | EPD_CS, EPD_DC, EPD_RST and EPD_BUSY accompany SPI and the BCLK, LRCLK and DIN audio path. |
<!-- catalogue-blocks:end -->
