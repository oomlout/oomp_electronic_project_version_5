# hardware/LittleWireISP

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

OOMP matched **12 of 19 eligible references (63.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_68_ohm`](https://oom.lt/electronic_resistor_0603_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3V6 | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3V6 | SOD-323 | Component family was inferred, but package size was not. |
| D3 | DIODESOD-123 | SOD-123 | Component family was inferred, but package size was not. |
| U1 | ATTINY45 | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U2 | 74AHC125-SOIC14 | SOIC14 | No supported OOMP component family could be inferred. |
| X1 | USBMINIBLARGE | USB-MINIB_LARGER | No supported OOMP component family could be inferred. |
| X2 | AVR ISP | 2X3_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/LittleWireISP)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_little_wire_isp_little_wire_isp_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [avr](../../navigation/board_pattern/programming/avr/README.md) / [example_0002](../board_pattern_programming_avr/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Little Wire ISP modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0599/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0668/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0671/README.md) |

[USB](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Capacitor](#circuit-5) | [Diode](#circuit-6) | [Resistor](#circuit-7) | [Buffer](#circuit-8) | [5.0V rail bypass](#circuit-9) | [Isp](#circuit-10) | [Reset bias](#circuit-11)

<a name="circuit-1"></a>
### USB · X1 · USBMINIBLARGE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [example_0001](../functional_block_communication_usb/example/example_0001/README.md) | X1 USBMINIBLARGE (unmatched) · D1 3V6 (unmatched) · D2 3V6 (unmatched) · [R1 68R](https://oom.lt/electronic_resistor_0603_68_ohm) · [R2 68R](https://oom.lt/electronic_resistor_0603_68_ohm) · [R3 1K5](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-2"></a>
### Indicator · D4 · LED0805_NOOUTLINE

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0104](../functional_block_indicator_status_power/example/example_0104/README.md) | [D4 LED0805_NOOUTLINE](https://oom.lt/electronic_led_0805) · [R4 470R](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-3"></a>
### Activity · D5 · LED0805_NOOUTLINE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0268](../functional_block_indicator_activity/example/example_0268/README.md) | [D5 LED0805_NOOUTLINE](https://oom.lt/electronic_led_0805) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATTINY45

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny45](../../navigation/functional_block/controller/microcontroller/attiny45/README.md) / [example_0001](../functional_block_controller_microcontroller_attiny45/example/example_0001/README.md)<br>↳ Local bypass · C2 100n · 5.0V to GND | U1 ATTINY45 (unmatched) · [C2 100n](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-5"></a>
### Capacitor · C3 · 100n

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0427](../functional_block_analog_capacitor/example/example_0427/README.md) | [C3 100n](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-6"></a>
### Diode · D3 · DIODESOD-123

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0247](../functional_block_analog_diode/example/example_0247/README.md) | D3 DIODESOD-123 (unmatched) |

<a name="circuit-7"></a>
### Resistor · R6 · 470R

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0266](../functional_block_analog_resistor/example/example_0266/README.md) | [R6 470R](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-8"></a>
### Buffer · U2 · 74AHC125-SOIC14

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Buffer · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [example_0006](../functional_block_communication_buffer/example/example_0006/README.md) | U2 74AHC125-SOIC14 (unmatched) |

<a name="circuit-9"></a>
### 5.0V rail bypass · C1 · 4u7

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 5.0V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0667](../functional_block_power_supply_bypass/example/example_0667/README.md) | [C1 4u7](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |

<a name="circuit-10"></a>
### Isp · X2 · AVR ISP

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Isp · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0004](../functional_block_programming_isp/example/example_0004/README.md) | X2 AVR ISP (unmatched) |

<a name="circuit-11"></a>
### Reset bias · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b6d224&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0060](../functional_block_programming_reset_bias/example/example_0060/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2 exposes the target VDDIO and LV programming lines. U2 separates HV and LV sides while R6 connects MISO-HV to PB2. PB3 and PB4 reach the USB clamps. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
