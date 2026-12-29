# board/TinyFPGA-A-Programmer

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

OOMP matched **5 of 10 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | JTAG | TinyFPGA:Pin_Header_Straight_1x05_Pitch2.54mm_SMD | Component family was inferred, but package size was not. |
| J3 | ICSP | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | Component family was inferred, but package size was not. |
| J4 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | Component family was inferred, but package size was not. |
| U1 | PIC16F1455-QFN16 | Housings_DFN_QFN:QFN-16-1EP_4x4mm_Pitch0.65mm | No supported OOMP component family could be inferred. |
| U2 | MIC5504-3.3YM5-TR | TinyFPGA:SOT23 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_CircuitPython_JTAG)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_circuit_python_jtag_tiny_fpga_a_programmer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [usb_jtag](../../navigation/board_pattern/programming/usb_jtag/README.md) / [example_0001](../board_pattern_programming_usb_jtag/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Tiny FPGA A Programmer modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0606/README.md) |

[USB and probes](#circuit-1) | [Linear regulator](#circuit-2) | [Microcontroller](#circuit-3) | [GPIO header](#circuit-4) | [Debug port](#circuit-5)

<a name="circuit-1"></a>
### USB and probes · J1 · USB

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB and probes · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0137](../functional_block_connector_usb/example/example_0137/README.md) | [J1 USB](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) · D+ TEST (unmatched) · D- TEST (unmatched) · VUSB TEST (unmatched) |

<a name="circuit-2"></a>
### Linear regulator · U2 · MIC5504-3.3YM5-TR

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0022](../functional_block_power_supply_linear_regulator/example/example_0022/README.md) | U2 MIC5504-3.3YM5-TR (unmatched) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Microcontroller · U1 · PIC16F1455-QFN16

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [pic16](../../navigation/functional_block/controller/microcontroller/pic16/README.md) / [example_0001](../functional_block_controller_microcontroller_pic16/example/example_0001/README.md) | U1 PIC16F1455-QFN16 (unmatched) · [C3 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### GPIO header · J4 · 6 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · GPIO header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0975](../functional_block_connector_header/example/example_0975/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | J4 CONN_01X06 (unmatched) |

<a name="circuit-5"></a>
### Debug port · ICSP · JTAG

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Debug port · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0012](../functional_block_programming_debug_port/example/example_0012/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) | J3 ICSP (unmatched) |
| [B6 · Debug port · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd9b26&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0013](../functional_block_programming_debug_port/example/example_0013/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jtag](../../navigation/functional_block/connector/jtag/README.md) / [header](../../navigation/functional_block/connector/jtag/header/README.md) | J2 JTAG (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 shares five JTAG contacts across one SMD and three staggered through-hole sites. Assembly unknown. U2 pin 4 marked NC joins VOUT on +3V3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 53 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B4) | PIC GPIO | GND and +3V3 accompany RA5, RA4, RC0 and RC1. The last pair shares J3 programming data and clock. VPP is absent. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B5) | PIC programming | VPP reaches U1 MCLR. ICSPDAT and ICSPCLK share RC0 and RC1 with J4. Pins 2 and 3 carry +3V3 and GND. Pin 6 is isolated. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B6) | Target JTAG | All four sites expose TMS, TCK, TDI, GND and TDO in order. U1 RC5 through RC2 carry the four signals. |
<!-- catalogue-blocks:end -->
