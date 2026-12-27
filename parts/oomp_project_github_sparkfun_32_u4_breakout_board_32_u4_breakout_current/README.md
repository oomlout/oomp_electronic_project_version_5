# Hardware/32U4_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **17 of 25 eligible references (68.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 30 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C9 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_18_pico_farad`](https://oom.lt/electronic_capacitor_0603_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG | 2X3 | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SJ1 | Power Select | SJ_3_PASTE2&3 | No supported OOMP component family could be inferred. |
| U1 | ATMEGA32U4 | QFN-44-NOPAD_1_1 | No supported OOMP component family could be inferred. |
| U2 | 3.3V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/32U4_Breakout_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="32 U4 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal and loads](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/clock/crystal/sparkfun/spar_90c707/README.md) | Y1 16MHz (unmatched) · [C2 18pF](https://oom.lt/electronic_capacitor_0603_18_pico_farad) · [C3 18pF](https://oom.lt/electronic_capacitor_0603_18_pico_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/programming/reset/sparkfun/spar_90c707/README.md) | S1 SWITCH-SMD (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B19 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/programming/isp/sparkfun/spar_90c707/README.md) | J1 AVR_SPI_PRG (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/indicator/status/power/sparkfun/spar_90c707/README.md) | [LED1 Power](https://oom.lt/electronic_led_0603) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA32U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega32/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/controller/microcontroller/atmega32/sparkfun/spar_90c707/README.md) | U1 ATMEGA32U4 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3V_REG_LDOSMD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_90c707/README.md) | U2 3.3V_REG_LDOSMD (unmatched) · [C8 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_90c707/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B18 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/power_supply/rail_selector/sparkfun/spar_90c707/README.md) | SJ1 Power Select (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_55b432](../../navigation/functional_block/analog/capacitor/sparkfun/spar_55b432/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_55b432](../../navigation/functional_block/analog/capacitor/sparkfun/spar_55b432/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_55b432](../../navigation/functional_block/analog/capacitor/sparkfun/spar_55b432/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/analog/capacitor/sparkfun/spar_426b34/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_90c707/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/spar_90c707/README.md) | [R2 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B12 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/README.md) / [spar_90c707_b12](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/spar_90c707_b12/README.md) | [R3 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/connector/header/sparkfun/spar_90c707/README.md) | [JP3 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · I²C access + UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_90c707_b14](../../navigation/functional_block/connector/header/sparkfun/spar_90c707_b14/README.md) | [JP1 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B15 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_90c707_b15](../../navigation/functional_block/connector/header/sparkfun/spar_90c707_b15/README.md) | [JP2 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B16 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/connector/usb/sparkfun/spar_90c707/README.md) | X1 USBSMD (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90c707&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_90c707/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 brings out UART and I2C. JP2 exposes port F, JP3 port B and J1 ISP. SJ1 selects VCC between the two rails. UCAP and AREF have separate capacitors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 126 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes PB0, PB4, PB5, PB6, PB7, PE6 · connects to U1 ATMEGA32U4 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | I²C access + UART serial | Exposes 3.3V, 5V, GND, PD4, PD5, PD6, PD7 and more · connects to U1 ATMEGA32U4 |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Digital I/O | Connect external digital inputs or outputs · Exposes 3.3V, 5V, GND, PC6, PC7, PF0, PF1 and more · connects to U1 ATMEGA32U4 |
<!-- catalogue-blocks:end -->
