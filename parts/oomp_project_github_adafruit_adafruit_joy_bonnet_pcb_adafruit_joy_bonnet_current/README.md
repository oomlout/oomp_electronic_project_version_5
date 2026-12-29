# Adafruit Joy Bonnet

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

OOMP matched **9 of 11 eligible references (81.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| SW1, SW2, SW3, SW4, SW5, SW8 | 6 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U1 | 1 | [`electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr`](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| UNK1, UNK2 | 2 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JOY1 | JOYSTICK_ANALOG_XY | JOYSTICK_ANALOG_MINITHM | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_BONNETSMT | PI_BONNET_SMT | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Joy-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_joy_bonnet_pcb_adafruit_joy_bonnet_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [joystick](../../navigation/board_pattern/input/joystick/README.md) / [example_0003](../board_pattern_input_joystick/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Joy Bonnet modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0024/README.md) · [I²C](../interface_digital_i2c/example/example_0650/README.md) · [SPI](../interface_digital_spi/example/example_0280/README.md) · [UART](../interface_digital_uart/example/example_0338/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0015/README.md) |

[Joystick](#circuit-1) | [GPIO header](#circuit-2) | [Switch](#circuit-3)

<a name="circuit-1"></a>
### Joystick · JOY1 · JOYSTICK_ANALOG_XY

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Joystick · JOY1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0005](../functional_block_input_joystick/example/example_0005/README.md) | JOY1 JOYSTICK_ANALOG_XY (unmatched) · [U1 ADS1015](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) |

<a name="circuit-2"></a>
### GPIO header · RPI1 · 42 pads

| Circuit and taxonomy | Components |
|---|---|
| [B2 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [example_0013](../functional_block_connector_header_raspberry_pi/example/example_0013/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNETSMT (unmatched) |

<a name="circuit-3"></a>
### Switch · 6 × EVQQ · 2 × KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0263](../functional_block_input_switch/example/example_0263/README.md) | [SW1 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B4 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0265](../functional_block_input_switch/example/example_0265/README.md) | [SW2 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B5 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0266](../functional_block_input_switch/example/example_0266/README.md) | [SW3 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B6 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0267](../functional_block_input_switch/example/example_0267/README.md) | [SW4 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B7 · Switch · SW5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0268](../functional_block_input_switch/example/example_0268/README.md) | [SW5 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B8 · Switch · SW8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0269](../functional_block_input_switch/example/example_0269/README.md) | [SW8 EVQQ](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B9 · Switch · UNK1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0270](../functional_block_input_switch/example/example_0270/README.md) | [UNK1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
| [B10 · Switch · UNK2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a304ef&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0264](../functional_block_input_switch/example/example_0264/README.md) | [UNK2 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

1 and 2 become UNK1 and UNK2. They ground PLAYER2 and PLAYER1 respectively. ADC ADDR, ALERT and AIN2/3 are unassigned.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 88 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B2) | Pi interface | SDA and SCL reach U1. Eight buttons ground host inputs. BCLK, LRCLK and DIN have no audio peer. |
<!-- catalogue-blocks:end -->
