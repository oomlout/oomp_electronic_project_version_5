# Hardware/AVR-Pocket-Programmer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **24 of 32 eligible references (75.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 38 footprints. The last render placed 19 component models. Check model coverage for JP2, JP3, C1, Q1, X2, S1, F1, U1, U2. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D3, LED1, LED2 | 4 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6, R9 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$3, U$4, U$5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 500mA | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| JP2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP3 | AVR_SPI_PROG2SHROUDED_SMD | 2X5-SHROUDED_SMD | No supported OOMP component family could be inferred. |
| Q1 | 12 MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| S1 | Power Select | AYZ0202 | check pole mapping |
| U1 | ATTINY2313S-20 | SO20L | No supported OOMP component family could be inferred. |
| U2 | 74ACT125D | SO014 | No supported OOMP component family could be inferred. |
| X2 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pocket_AVR_Programmer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [avr](../../navigation/board_pattern/programming/avr/README.md) / [example_0001](../board_pattern_programming_avr/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="AVR Pocket Programmer modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0147/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0113/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0326/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0363/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0370/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0144/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal](#circuit-1) | [Buffer](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Microcontroller](#circuit-5) | [Capacitor](#circuit-6) | [Resistor](#circuit-7) | [USB](#circuit-8) | [Power header](#circuit-9) | [USB](#circuit-10) | [Status](#circuit-11) | [Input switch](#circuit-12) | [Isp](#circuit-13) | [Reset bias](#circuit-14) | [Overcurrent](#circuit-15)

<a name="circuit-1"></a>
### Crystal · Q1 · 12 MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0119](../functional_block_clock_crystal/example/example_0119/README.md) | Q1 12 MHz (unmatched) · [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C3 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-2"></a>
### Buffer · U2 · 74ACT125D

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buffer · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [example_0012](../functional_block_communication_buffer/example/example_0012/README.md) | U2 74ACT125D (unmatched) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R10 22K](https://oom.lt/electronic_resistor_0603_22000_ohm) |

<a name="circuit-3"></a>
### Activity · Blue · Red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0586](../functional_block_indicator_activity/example/example_0586/README.md) | [D1 Blue](https://oom.lt/electronic_led_0603_blue) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0587](../functional_block_indicator_activity/example/example_0587/README.md) | [D2 Red](https://oom.lt/electronic_led_0603_red) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Indicator · D3 · Blue

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0241](../functional_block_indicator_status_power/example/example_0241/README.md) | [D3 Blue](https://oom.lt/electronic_led_0603_blue) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ATTINY2313-20S

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny231320](../../navigation/functional_block/controller/microcontroller/attiny231320/README.md) / [example_0001](../functional_block_controller_microcontroller_attiny231320/example/example_0001/README.md)<br>↳ Local bypass · C1 10uF · VCC to GND (inferred, 2.51 mm) | U1 ATTINY2313-20S (unmatched) |
| [B15 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-6"></a>
### Capacitor · C2 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1059](../functional_block_analog_capacitor/example/example_1059/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Resistor · R3 · 1.5K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0784](../functional_block_analog_resistor/example/example_0784/README.md) | [R3 1.5K](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-8"></a>
### USB · 2 × 27

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0021](../functional_block_communication_usb_series_resistor/example/example_0021/README.md) | [R1 27](https://oom.lt/electronic_resistor_0603_27_ohm) |
| [B10 · USB · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0022](../functional_block_communication_usb_series_resistor/example/example_0022/README.md) | [R2 27](https://oom.lt/electronic_resistor_0603_27_ohm) |

<a name="circuit-9"></a>
### Power header · JP1 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1995](../functional_block_connector_header/example/example_1995/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 Power Select](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### USB · X2 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0265](../functional_block_connector_usb/example/example_0265/README.md) | X2 USBSMD (unmatched) |

<a name="circuit-11"></a>
### Status · 2 × Blue

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Status · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0391](../functional_block_indicator_status/example/example_0391/README.md) | [LED1 Blue](https://oom.lt/electronic_led_0603_blue) |
| [B14 · Status · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0392](../functional_block_indicator_status/example/example_0392/README.md) | [LED2 Blue](https://oom.lt/electronic_led_0603_blue) |

<a name="circuit-12"></a>
### Input switch · S1 · Power Select

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0026](../functional_block_power_supply_input_switch/example/example_0026/README.md) | [S1 Power Select](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-13"></a>
### Isp · AVR_SPI_PRG_6PTH · AVR_SPI_PROG2SHROUDED_SMD

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Isp · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0016](../functional_block_programming_isp/example/example_0016/README.md) | JP2 AVR_SPI_PRG_6PTH (unmatched) |
| [B18 · Isp · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0017](../functional_block_programming_isp/example/example_0017/README.md) | JP3 AVR_SPI_PROG2SHROUDED_SMD (unmatched) |

<a name="circuit-14"></a>
### Reset bias · R6 · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0116](../functional_block_programming_reset_bias/example/example_0116/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-15"></a>
### Overcurrent · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65e460&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0044](../functional_block_protection_overcurrent/example/example_0044/README.md) | F1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes the local ISP bus. JP3 carries a separate target bus with CTL-controlled buffer and switchable target power. LED1 and LED2 are on the USB lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | VCC contacts | Both contacts are on VCC. No return is present on this header. |
<!-- catalogue-blocks:end -->
