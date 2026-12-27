# Adafruit Mini TFT Wing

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

OOMP matched **4 of 11 eligible references (36.4%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | ATSAMD09D14A-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| SW2 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW3 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW4 | NAVSWITCHSKQUABAUE010 | SKQUBAE010 | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_0.9IN_160X80 | TFT_0.96IN_160X80 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Mini-TFT-with-Joystick-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mini_tft_with_joystick_featherwing_pcb_adafruit_mini_tft_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [spi](../../navigation/board_pattern/display_breakout/spi/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Mini TFT Wing modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TFT and light](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [spi_tft](../../navigation/functional_block/display/panel/spi_tft/README.md) / [160x80](../../navigation/functional_block/display/panel/spi_tft/160x80/README.md) / [adafruit](../../navigation/functional_block/display/panel/spi_tft/160x80/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/display/panel/spi_tft/160x80/adafruit/adaf_00503b/README.md) | U$2 DISP_LCD_0.9IN_160X80 (unmatched) · [R1 10](https://oom.lt/electronic_resistor_0603_10_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_00503b/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATSAMD09D14A-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09d14amu](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/adafruit/adaf_00503b/README.md) | IC2 ATSAMD09D14A-MU (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [adafruit](../../navigation/functional_block/configuration/chip_select/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/configuration/chip_select/adafruit/adaf_00503b/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B5 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [adafruit](../../navigation/functional_block/configuration/chip_select/adafruit/README.md) / [adaf_00503b_b5](../../navigation/functional_block/configuration/chip_select/adafruit/adaf_00503b_b5/README.md) | SJ5 SOLDERJUMPER (unmatched) |
| [B6 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [adafruit](../../navigation/functional_block/configuration/chip_select/adafruit/README.md) / [adaf_00503b_b6](../../navigation/functional_block/configuration/chip_select/adafruit/adaf_00503b_b6/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B7 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_00503b/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B8 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_00503b_b8](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_00503b_b8/README.md) | SJ6 SOLDERJUMPER (unmatched) |
| [B9 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_00503b_b9](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_00503b_b9/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/configuration/strap/adafruit/adaf_00503b/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_00503b_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_00503b_b11/README.md) | SJ9 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/connector/header/feather/adafruit/adaf_00503b/README.md) | MS1 FEATHERWING (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/input/switch/adafruit/adaf_00503b/README.md) | SW2 EVQQ (unmatched) |
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_00503b_b14](../../navigation/functional_block/input/switch/adafruit/adaf_00503b_b14/README.md) | SW3 EVQQ (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_00503b_b15](../../navigation/functional_block/input/switch/adafruit/adaf_00503b_b15/README.md) | SW4 NAVSWITCHSKQUABAUE010 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Debug bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_bias](../../navigation/functional_block/programming/debug_bias/README.md) / [adafruit](../../navigation/functional_block/programming/debug_bias/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/programming/debug_bias/adafruit/adaf_00503b/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/programming/reset/adafruit/adaf_00503b/README.md) | SW1 KMR2 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_00503b](../../navigation/functional_block/test/contact/adafruit/adaf_00503b/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_00503b_b19](../../navigation/functional_block/test/contact/adafruit/adaf_00503b_b19/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Panel value says 0.9 inch, footprint 0.96 inch. Both give 160x80. Confirm fit. SJ1 to SJ6 select CS and DC. SJ8 and SJ9 strap IC2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 109 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B12) | TFT and controls | SCK and MOSI go to the panel. Jumpers select CS and DC. SDA and SCL reach IC2 for controls. |
<!-- catalogue-blocks:end -->
