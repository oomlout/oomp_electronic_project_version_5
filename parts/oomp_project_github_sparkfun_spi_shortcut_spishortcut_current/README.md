# Hardware/SPIShortcut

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

OOMP matched **9 of 14 eligible references (64.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STAT0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | FT245RL | SSOP28DB | No supported OOMP component family could be inferred. |
| IC2 | ATMEGA168 | TQFP32-08 | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| UNK3.3V0 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SPI_Shortcut)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spi_shortcut_spishortcut_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_interface](../../navigation/board_pattern/usb_interface/README.md) / [spi](../../navigation/board_pattern/usb_interface/spi/README.md) / [example_0001](../board_pattern_usb_interface_spi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SPIShortcut modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0346/README.md) · [SPI](../interface_digital_spi/example/example_0156/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0117/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0113/README.md) |

[Reset](#circuit-1) | [Activity](#circuit-2) | [Microcontroller](#circuit-3) | [Linear regulator](#circuit-4) | [Usb fifo](#circuit-5) | [I²C header](#circuit-6) | [SPI header](#circuit-7) | [USB](#circuit-8) | [IOVDD rail bypass](#circuit-9) | [3.3V rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Reset · S1 · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0146](../functional_block_programming_reset/example/example_0146/README.md) | S1 TAC_SWITCHSMD (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Activity · STAT0 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · STAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0549](../functional_block_indicator_activity/example/example_0549/README.md) | [STAT0 RED](https://oom.lt/electronic_led_0603_red) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-3"></a>
### Microcontroller · IC2 · ATMEGA168

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [example_0006](../functional_block_controller_microcontroller_atmega168/example/example_0006/README.md) | IC2 ATMEGA168 (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · UNK3.3V0 · V_REG_LDOSMD

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · UNK3.3V0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0067](../functional_block_power_supply_linear_regulator/example/example_0067/README.md) | UNK3.3V0 V_REG_LDOSMD (unmatched) · [C2 0.1u](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 10n](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |

<a name="circuit-5"></a>
### Usb fifo · IC1 · FT245RL

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Usb fifo · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_fifo](../../navigation/functional_block/communication/usb_fifo/README.md) / [ft245](../../navigation/functional_block/communication/usb_fifo/ft245/README.md) / [example_0001](../functional_block_communication_usb_fifo_ft245/example/example_0001/README.md) | IC1 FT245RL (unmatched) |

<a name="circuit-6"></a>
### I²C header · JP1 · 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1844](../functional_block_connector_header/example/example_1844/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### SPI header · JP3 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SPI header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1845](../functional_block_connector_header/example/example_1845/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP3 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B8 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0253](../functional_block_connector_usb/example/example_0253/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-9"></a>
### IOVDD rail bypass · C1 · 0.1u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · IOVDD rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1087](../functional_block_power_supply_bypass/example/example_1087/README.md) | [C1 0.1u](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C4 · 10u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=530b6d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1088](../functional_block_power_supply_bypass/example/example_1088/README.md) | [C4 10u](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

FT245RL D0 to D7 and handshake pins terminate on IC2. JP3 brings out SPI with CS and JP1 exposes reset, I2C and the two supply labels.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 97 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, RESET, SCL, SDA, VUSB · connects to IC2 ATMEGA168 / R1 10k |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | SPI access | Access the synchronous serial bus · Exposes 3.3V, CS, GND, MISO, MOSI, SCK · connects to IC2 ATMEGA168 |
<!-- catalogue-blocks:end -->
