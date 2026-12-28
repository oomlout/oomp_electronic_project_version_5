# Hardware/SparkFun_Polar-HeartRate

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

OOMP matched **24 of 31 eligible references (77.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_9_pico_farad`](https://oom.lt/electronic_capacitor_0402_9_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9, C11, C14 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R5 | 3 | [`electronic_resistor_0402_750_ohm`](https://oom.lt/electronic_resistor_0402_750_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$13, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 500mA-PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | 32kHz | CRYSTAL-32KHZ-SMD_EPSON_MC146 | Component family was inferred, but package size was not. |
| U1 | RMCM01 | RMCM01 | No supported OOMP component family could be inferred. |
| U2 | PIC16F913 | SO-28W | No supported OOMP component family could be inferred. |
| U3 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U10 | PIC-ICSPPTH | MOLEX-1X6 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Polar_Heart_Rate_Monitor_Interface)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [uart](../../navigation/board_pattern/sensor_breakout/uart/README.md) / [example_0001](../board_pattern_sensor_breakout_uart/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Polar Heart Rate modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0168/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0243/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0278/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0287/README.md) |

[Heart rate sensor](#circuit-1) | [Crystal](#circuit-2) | [Microcontroller](#circuit-3) | [Usb uart](#circuit-4) | [Mode](#circuit-5) | [Strap](#circuit-6) | [Activity](#circuit-7) | [UART header](#circuit-8) | [GPIO header](#circuit-9) | [ISP header](#circuit-10) | [USB](#circuit-11) | [3.3V rail bypass](#circuit-12) | [Discharge](#circuit-13) | [Overcurrent](#circuit-14)

<a name="circuit-1"></a>
### Heart rate sensor · U1 · RMCM01

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Heart rate sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [heart_rate](../../navigation/functional_block/sensor/heart_rate/README.md) / [rmcm01](../../navigation/functional_block/sensor/heart_rate/rmcm01/README.md) / [example_0001](../functional_block_sensor_heart_rate_rmcm01/example/example_0001/README.md) | U1 RMCM01 (unmatched) · [R4 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R2 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-2"></a>
### Crystal · Q1 · 32kHz

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0105](../functional_block_clock_crystal/example/example_0105/README.md) | Q1 32kHz (unmatched) · [C1 9pF](https://oom.lt/electronic_capacitor_0402_9_pico_farad) · [C2 9pF](https://oom.lt/electronic_capacitor_0402_9_pico_farad) |

<a name="circuit-3"></a>
### Microcontroller · U2 · PIC16F913

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [pic16f913](../../navigation/functional_block/controller/microcontroller/pic16f913/README.md) / [example_0001](../functional_block_controller_microcontroller_pic16f913/example/example_0001/README.md)<br>↳ Local bypass · C8 0.1uF · 5V to GND | U2 PIC16F913 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-4"></a>
### Usb uart · U3 · FT232RL-BASICSSOP

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Usb uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0008](../functional_block_communication_usb_uart_ft232/example/example_0008/README.md)<br>↳ Local bypass · C11 0.1uF · 3.3V to GND<br>↳ Local bypass · C14 0.1uF · 5V to GND | U3 FT232RL-BASICSSOP (unmatched) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · SJ1 SOLDERJUMPERNC2 (unmatched) |

<a name="circuit-5"></a>
### Mode · SJ2 · SOLDERJUMPERNO

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0050](../functional_block_configuration_mode/example/example_0050/README.md) | SJ2 SOLDERJUMPERNO (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · SJ3 SOLDERJUMPERNO (unmatched) · SJ4 SOLDERJUMPERNO (unmatched) · SJ5 SOLDERJUMPERNO (unmatched) · SJ6 SOLDERJUMPERNO (unmatched) · SJ7 SOLDERJUMPERNO (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ8 · SOLDERJUMPERNO

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0655](../functional_block_configuration_strap/example/example_0655/README.md) | SJ8 SOLDERJUMPERNO (unmatched) · SJ9 SOLDERJUMPERNO (unmatched) |

<a name="circuit-7"></a>
### Activity · 2 × Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0529](../functional_block_indicator_activity/example/example_0529/README.md) | [LED1 Green](https://oom.lt/electronic_led_0603_green) · [R5 750](https://oom.lt/electronic_resistor_0402_750_ohm) |
| [B8 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0530](../functional_block_indicator_activity/example/example_0530/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 750](https://oom.lt/electronic_resistor_0402_750_ohm) |
| [B9 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0531](../functional_block_indicator_activity/example/example_0531/README.md) | [LED2 Red](https://oom.lt/electronic_led_0603_red) · [R1 750](https://oom.lt/electronic_resistor_0402_750_ohm) |

<a name="circuit-8"></a>
### UART header · JP2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1820](../functional_block_connector_header/example/example_1820/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-9"></a>
### GPIO header · JP3 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1821](../functional_block_connector_header/example/example_1821/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M09](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-10"></a>
### ISP header · U10 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · ISP header · U10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1822](../functional_block_connector_header/example/example_1822/README.md)<br>U10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) | U10 PIC-ICSPPTH (unmatched) |

<a name="circuit-11"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B13 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0250](../functional_block_connector_usb/example/example_0250/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B15 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0957](../functional_block_power_supply_bypass/example/example_0957/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-13"></a>
### Discharge · R9 · 330

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Discharge · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [discharge](../../navigation/functional_block/power_supply/discharge/README.md) / [example_0001](../functional_block_power_supply_discharge/example/example_0001/README.md) | [R9 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-14"></a>
### Overcurrent · F1 · 500mA-PTC

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0036](../functional_block_protection_overcurrent/example/example_0036/README.md) | F1 500mA-PTC (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RMCM01 HR reaches PIC RB0 through R4. R2 joins PIC RST to receiver RESET. PIC TX is RX at JP2 and the FT232. SJ1 separates PIC RX from USB-TX despite the NC name. SJ8 and SJ9 can ground programming lines. R9 spans 3.3V and GND. Forty-four via groups lack terminals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 137 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | PIC serial interface | RX shares PIC TX and FT232 RXD. TX reaches PIC RX and can link to USB-TX through SJ1. Pins 1 and 2 carry 5V and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | PIC analog and digital access | AN0 through AN3 reach U2 RA0 through RA3. P0 and P1 reach RC0 and RC1. Pins 7 through 9 carry 3.3V, 5V and GND. |
| [U10](oomp_normalized/presentation/functional_blocks.html#B12) | PIC programming | PGC, PGD and VPP reach U2 and share the PGC and PGD lines with SJ8 and SJ9. Pins 4 and 5 carry GND and 5V. PGM is unassigned. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.4 | RX | U2.17 (TX/RC6/SCL), U3.5 (RXD) | — | 53.56 |
| JP2.3 | TX | SJ1.2, U2.18 (RX/RC7/SDA) | — | 60.78 |
| JP3.1 | AN0 | U2.2 (RA0/AN0) | — | 14.45 |
| JP3.2 | AN1 | U2.3 (RA1/AN1) | — | 13.92 |
| JP3.3 | AN2 | U2.4 (RA2/AN2) | — | 13.40 |
| JP3.4 | AN3 | U2.5 (RA3/AN3) | — | 12.87 |
| JP3.5 | P0 | U2.11 (RC0) | — | 14.98 |
| JP3.6 | P1 | U2.12 (RC1) | — | 14.45 |
| U10.2 | PGC | SJ8.2, U2.27 (RB6/PGC) | — | 20.69 |
| U10.3 | PGD | SJ9.2, U2.28 (RB7/PGD) | — | 24.93 |
| U10.6 | VPP | U2.1 (MCLR/VPP) | R6 10K to 5V | 9.72 |
<!-- catalogue-blocks:end -->
