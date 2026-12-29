# hardware/PicoBoard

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

OOMP matched **29 of 41 eligible references (70.7%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C8, C9, C10, C11 | 9 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R10, R11, R12, R13 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R8, R9 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel`](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U8 | 1 | [`electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt`](https://oom.lt/electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | AVR Prog. | 2X3 | No supported OOMP component family could be inferred. |
| S2 | 12mm Button | TACTILE-SMD-12MM | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U4 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U5 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U6 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U7 | TEMT6000 | TEMT6000-SEN | No supported OOMP component family could be inferred. |
| U9 | MIC9.7MM | MIC-9.7MM | No supported OOMP component family could be inferred. |
| U10 | SLIDER60MM | SLIDER | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/PicoBoard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pico_board_pico_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [example_0004](../board_pattern_sensor_optical/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pico Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0008/README.md) · [UART](../interface_digital_uart/example/example_0012/README.md) · [USB data](../interface_digital_usb/example/example_0011/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0007/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0017/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0020/README.md) |

[Amplifier](#circuit-1) | [Optical sensor](#circuit-2) | [Resistance](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Capacitor](#circuit-6) | [Reference filter](#circuit-7) | [Resonator](#circuit-8) | [Usb uart](#circuit-9) | [USB](#circuit-10) | [Slider potentiometer](#circuit-11) | [Switch](#circuit-12) | [5V rail bypass](#circuit-13) | [Isp](#circuit-14) | [Reset bias](#circuit-15)

<a name="circuit-1"></a>
### Amplifier · U8 · LMV358

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0038](../functional_block_audio_amplifier/example/example_0038/README.md) | [U8 LMV358](https://oom.lt/electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt) · U9 MIC9.7MM (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R8 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-2"></a>
### Optical sensor · U7 · TEMT6000

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Optical sensor · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [temt6000](../../navigation/functional_block/sensor/optical/temt6000/README.md) / [example_0001](../functional_block_sensor_optical_temt6000/example/example_0001/README.md) | U7 TEMT6000 (unmatched) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C7 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Resistance · 4 × 2.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistance · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [example_0001](../functional_block_input_resistance/example/example_0001/README.md) | U3 2.5mm (unmatched) · [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Resistance · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [example_0002](../functional_block_input_resistance/example/example_0002/README.md) | U4 2.5mm (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Resistance · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [example_0003](../functional_block_input_resistance/example/example_0003/README.md) | U5 2.5mm (unmatched) · [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Resistance · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [example_0004](../functional_block_input_resistance/example/example_0004/README.md) | U6 2.5mm (unmatched) · [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Activity · Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0608](../functional_block_indicator_activity/example/example_0608/README.md) | [LED2 Green](https://oom.lt/electronic_led_0603_green) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0609](../functional_block_indicator_activity/example/example_0609/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U2 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0010](../functional_block_controller_microcontroller_atmega328/example/example_0010/README.md) | U2 ATMEGA328 (unmatched) |

<a name="circuit-6"></a>
### Capacitor · 4 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1485](../functional_block_analog_capacitor/example/example_1485/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0770](../functional_block_analog_capacitor/example/example_0770/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0770](../functional_block_analog_capacitor/example/example_0770/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0770](../functional_block_analog_capacitor/example/example_0770/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Reference filter · C6 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reference filter · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0007](../functional_block_analog_reference_filter/example/example_0007/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Resonator · Y1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0018](../functional_block_clock_resonator/example/example_0018/README.md) | Y1 16MHz (unmatched) |

<a name="circuit-9"></a>
### Usb uart · U1 · FT232RLSSOP

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0004](../functional_block_communication_usb_uart_ft232/example/example_0004/README.md) | [U1 FT232RLSSOP](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) |

<a name="circuit-10"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B17 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0186](../functional_block_connector_usb/example/example_0186/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-11"></a>
### Slider potentiometer · U10 · SLIDER60MM

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Slider potentiometer · U10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [slider_potentiometer](../../navigation/functional_block/input/slider_potentiometer/README.md) / [example_0002](../functional_block_input_slider_potentiometer/example/example_0002/README.md) | U10 SLIDER60MM (unmatched) |

<a name="circuit-12"></a>
### Switch · S2 · 12mm Button

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0445](../functional_block_input_switch/example/example_0445/README.md) | S2 12mm Button (unmatched) |

<a name="circuit-13"></a>
### 5V rail bypass · C5 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1146](../functional_block_power_supply_bypass/example/example_1146/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-14"></a>
### Isp · J1 · AVR Prog.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Isp · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0009](../functional_block_programming_isp/example/example_0009/README.md) | J1 AVR Prog. (unmatched) |

<a name="circuit-15"></a>
### Reset bias · R3 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0081](../functional_block_programming_reset_bias/example/example_0081/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 carries ISP and RES. USB uses a separate FT232RL bridge. RA through RD are independent pulled-up jack inputs. The slider, light and microphone branches terminate separately at U2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 154 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
