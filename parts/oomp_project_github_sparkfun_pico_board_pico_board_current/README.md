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

OOMP matched **26 of 41 eligible references (63.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C8, C9, C10, C11 | 9 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R10, R11, R12, R13 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R8, R9 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | AVR Prog. | 2X3 | No supported OOMP component family could be inferred. |
| S2 | 12mm Button | TACTILE-SMD-12MM | No supported OOMP component family could be inferred. |
| U1 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U4 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U5 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U6 | 2.5mm | STEREOJACK2.5MM | No supported OOMP component family could be inferred. |
| U7 | TEMT6000 | TEMT6000-SEN | No supported OOMP component family could be inferred. |
| U8 | LMV358 | SO08 | No supported OOMP component family could be inferred. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_interface](../../navigation/board_pattern/sensor_interface/README.md) / [usb](../../navigation/board_pattern/sensor_interface/usb/README.md) / [sparkfun](../../navigation/board_pattern/sensor_interface/usb/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Pico Board modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Sensor](#sensor-blocks) | [Input](#input-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sound input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [sparkfun](../../navigation/functional_block/audio/amplifier/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/audio/amplifier/sparkfun/spar_05fc76/README.md) | U8 LMV358 (unmatched) · U9 MIC9.7MM (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R8 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · D1 MBRA140 (unmatched) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Light input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [temt6000](../../navigation/functional_block/sensor/optical/temt6000/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/temt6000/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/sensor/optical/temt6000/sparkfun/spar_05fc76/README.md) | U7 TEMT6000 (unmatched) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C7 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistance A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [sparkfun](../../navigation/functional_block/input/resistance/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/input/resistance/sparkfun/spar_05fc76/README.md) | U3 2.5mm (unmatched) · [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Resistance B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [sparkfun](../../navigation/functional_block/input/resistance/sparkfun/README.md) / [spar_05fc76_b4](../../navigation/functional_block/input/resistance/sparkfun/spar_05fc76_b4/README.md) | U4 2.5mm (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Resistance C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [sparkfun](../../navigation/functional_block/input/resistance/sparkfun/README.md) / [spar_05fc76_b5](../../navigation/functional_block/input/resistance/sparkfun/spar_05fc76_b5/README.md) | U5 2.5mm (unmatched) · [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Resistance D](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [resistance](../../navigation/functional_block/input/resistance/README.md) / [sparkfun](../../navigation/functional_block/input/resistance/sparkfun/README.md) / [spar_05fc76_b6](../../navigation/functional_block/input/resistance/sparkfun/spar_05fc76_b6/README.md) | U6 2.5mm (unmatched) · [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Slider potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [slider_potentiometer](../../navigation/functional_block/input/slider_potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/slider_potentiometer/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/input/slider_potentiometer/sparkfun/spar_05fc76/README.md) | U10 SLIDER60MM (unmatched) |
| [B19 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/input/switch/sparkfun/spar_05fc76/README.md) | S2 12mm Button (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_701cca](../../navigation/functional_block/indicator/activity/sparkfun/spar_701cca/README.md) | [LED2 Green](https://oom.lt/electronic_led_0603_green) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_701cca_b2](../../navigation/functional_block/indicator/activity/sparkfun/spar_701cca_b2/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_05fc76/README.md) | U2 ATMEGA328 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_b6a500](../../navigation/functional_block/analog/capacitor/sparkfun/spar_b6a500/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/analog/capacitor/sparkfun/spar_05fc76/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/analog/capacitor/sparkfun/spar_05fc76/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/analog/capacitor/sparkfun/spar_05fc76/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_05fc76/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/clock/resonator/sparkfun/spar_05fc76/README.md) | Y1 16MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_05fc76/README.md) | U1 FT232RLSSOP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/connector/usb/sparkfun/spar_05fc76/README.md) | X1 USBSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_701cca_b9](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_701cca_b9/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/programming/isp/sparkfun/spar_05fc76/README.md) | J1 AVR Prog. (unmatched) |
| [B22 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=05fc76&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_05fc76](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_05fc76/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 carries ISP and RES. USB uses a separate FT232RL bridge. RA through RD are independent pulled-up jack inputs. The slider, light and microphone branches terminate separately at U2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 154 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
