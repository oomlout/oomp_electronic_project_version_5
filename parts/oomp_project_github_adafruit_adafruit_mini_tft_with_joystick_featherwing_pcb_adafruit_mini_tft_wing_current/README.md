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

OOMP matched **7 of 11 eligible references (63.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| SW2, SW3 | 2 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | ATSAMD09D14A-MU | QFN24_4MM | Numbered PCB contacts differ from catalogue pins. Check tabs and exposed pads. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| SW4 | NAVSWITCHSKQUABAUE010 | SKQUBAE010 | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_0.9IN_160X80 | TFT_0.96IN_160X80 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Mini-TFT-with-Joystick-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mini_tft_with_joystick_featherwing_pcb_adafruit_mini_tft_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0001](../board_pattern_display_tft/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Mini TFT Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0003/README.md) · [SPI](../interface_digital_spi/example/example_0003/README.md) · [USB data](../interface_digital_usb/example/example_0003/README.md) · [SWD](../interface_programming_swd/example/example_0002/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0002/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0003/README.md) |

[Panel](#circuit-1) | [Pullups · I²C](#circuit-2) | [Microcontroller](#circuit-3) | [Chip select](#circuit-4) | [Signal link](#circuit-5) | [Strap](#circuit-6) | [Power and data header](#circuit-7) | [Switch](#circuit-8) | [Debug bias](#circuit-9) | [Reset](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Panel · U$2 · DISP_LCD_0.9IN_160X80

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [spi_tft](../../navigation/functional_block/display/panel/spi_tft/README.md) / [160x80](../../navigation/functional_block/display/panel/spi_tft/160x80/README.md) / [example_0001](../functional_block_display_panel_spi_tft_160x80/example/example_0001/README.md) | U$2 DISP_LCD_0.9IN_160X80 (unmatched) · [R1 10](https://oom.lt/electronic_resistor_0603_10_ohm) |

<a name="circuit-2"></a>
### Pullups · I²C · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0001](../functional_block_communication_i2c_pullups/example/example_0001/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Microcontroller · IC2 · ATSAMD09D14A-MU

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09d14amu](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) / [example_0001](../functional_block_controller_microcontroller_atsamd09d14amu/example/example_0001/README.md) | [IC2 ATSAMD09D14A-MU](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_24_microchip_atsamd09d14a_mut) (candidate) |

<a name="circuit-4"></a>
### Chip select · 2 × SOLDERJUMPER · SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Chip select · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0001](../functional_block_configuration_chip_select/example/example_0001/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B5 · Chip select · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0002](../functional_block_configuration_chip_select/example/example_0002/README.md) | SJ5 SOLDERJUMPER (unmatched) |
| [B6 · Chip select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0003](../functional_block_configuration_chip_select/example/example_0003/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-5"></a>
### Signal link · 2 × SOLDERJUMPER · SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Signal link · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0001](../functional_block_configuration_signal_link/example/example_0001/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B8 · Signal link · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0002](../functional_block_configuration_signal_link/example/example_0002/README.md) | SJ6 SOLDERJUMPER (unmatched) |
| [B9 · Signal link · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0003](../functional_block_configuration_signal_link/example/example_0003/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-6"></a>
### Strap · 2 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0001](../functional_block_configuration_strap/example/example_0001/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B11 · Strap · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0002](../functional_block_configuration_strap/example/example_0002/README.md) | SJ9 SOLDERJUMPER (unmatched) |

<a name="circuit-7"></a>
### Power and data header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power and data header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0001](../functional_block_connector_header_feather/example/example_0001/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-8"></a>
### Switch · 2 × EVQQ · NAVSWITCHSKQUABAUE010

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0001](../functional_block_input_switch/example/example_0001/README.md) | [SW2 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B14 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0002](../functional_block_input_switch/example/example_0002/README.md) | [SW3 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B15 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0003](../functional_block_input_switch/example/example_0003/README.md) | SW4 NAVSWITCHSKQUABAUE010 (unmatched) |

<a name="circuit-9"></a>
### Debug bias · R7 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Debug bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_bias](../../navigation/functional_block/programming/debug_bias/README.md) / [example_0001](../functional_block_programming_debug_bias/example/example_0001/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-10"></a>
### Reset · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0001](../functional_block_programming_reset/example/example_0001/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-11"></a>
### Test contacts · 2 × TESTPOINTROUND2MM

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0001](../functional_block_test_contact/example/example_0001/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B19 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00503b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0002](../functional_block_test_contact/example/example_0002/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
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
