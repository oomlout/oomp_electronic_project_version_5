# Adafruit USB Power Gauge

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C8 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1, L2, L3, L5, L6 | 5 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L4 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R6 | 3 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC3 | ATTINY85SV-10 | SOIC8 | No supported OOMP component family could be inferred. |
| RSHUNT0 | 0.1/1% 0.1W+ | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| U2 | INA169 | SOT23-5 | No supported OOMP component family could be inferred. |
| X2 | USB_TYPEA_CLIENTTHM | USB_A-THM | No supported OOMP component family could be inferred. |
| X3 | USB_TYPEAPTHFML | USB_HOST-PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Power-Gauge-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_power_gauge_pcb_adafruit_usb_power_gauge_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [current](../../navigation/board_pattern/sensor_breakout/current/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/current/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit USB Power Gauge modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Ina169](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [ina169](../../navigation/functional_block/sensor/current/ina169/README.md) / [adafruit](../../navigation/functional_block/sensor/current/ina169/adafruit/README.md) / [adaf_c29c2f](../../navigation/functional_block/sensor/current/ina169/adafruit/adaf_c29c2f/README.md) | U2 INA169 (unmatched) · [RSHUNT0 0.1/1% 0.1W+](https://oom.lt/electronic_resistor_0805_0_1_ohm) (candidate) · [R2 10K 1%](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charlieplex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [charlieplex](../../navigation/functional_block/indicator/charlieplex/README.md) / [adafruit](../../navigation/functional_block/indicator/charlieplex/adafruit/README.md) / [adaf_c29c2f](../../navigation/functional_block/indicator/charlieplex/adafruit/adaf_c29c2f/README.md) | [L1 Blue](https://oom.lt/electronic_led_0805_blue) · [L2 Blue](https://oom.lt/electronic_led_0805_blue) · [L3 Blue](https://oom.lt/electronic_led_0805_blue) · [L4 Green](https://oom.lt/electronic_led_0805_green) · [L5 Blue](https://oom.lt/electronic_led_0805_blue) · [L6 Blue](https://oom.lt/electronic_led_0805_blue) · [R1 470](https://oom.lt/electronic_resistor_0805_470_ohm) · [R3 470](https://oom.lt/electronic_resistor_0805_470_ohm) · [R6 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATTINY85V-10S](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/attiny85/adafruit/README.md) / [adaf_c29c2f](../../navigation/functional_block/controller/microcontroller/attiny85/adafruit/adaf_c29c2f/README.md) | IC3 ATTINY85V-10S (unmatched) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Gauge signal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c29c2f](../../navigation/functional_block/connector/header/adafruit/adaf_c29c2f/README.md) | [JP1 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_c29c2f_b5](../../navigation/functional_block/connector/header/adafruit/adaf_c29c2f_b5/README.md) | [JP2 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B6 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_c29c2f](../../navigation/functional_block/connector/usb/adafruit/adaf_c29c2f/README.md) | X3 USB_TYPEAPTHFML (unmatched) |
| [B7 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c29c2f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_c29c2f_b7](../../navigation/functional_block/connector/usb/adafruit/adaf_c29c2f_b7/README.md) | X2 USB_TYPEA_CLIENTTHM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2 and X3 share D+ and D-. The shunt separates VBUS from VIN-. OUT reaches JP1 and IC3 PB3. JP2 exposes TX, MOSI, SCK and reset for access to the controller.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 52 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Gauge signal | Access the ATtiny85 OUT line on a single contact. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | SPI access | Access the synchronous serial bus · Exposes GND, MOSI, RST, SCK, TX, VIN- · connects to IC3 ATTINY85V-10S / C8 10uF |
<!-- catalogue-blocks:end -->
