# Hardware/SparkFun_BadgerStick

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

OOMP matched **20 of 31 eligible references (64.5%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C7, C8 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_15_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP1 | USBPCB | USB-A-PCB | No supported OOMP component family could be inferred. |
| Q1 | DMG2307L | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD-REDUNDANT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | MIC5205-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| Y1 | 4MHz | RESONATOR-SMD_MED | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BadgerStick)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Badger Stick modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · VCC sources](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [sparkfun](../../navigation/functional_block/power_supply/source_selection/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/power_supply/source_selection/sparkfun/spar_605436/README.md) | Q1 DMG2307L (unmatched) · D1 MBRA140 (unmatched) |
| [B6 · MIC5205-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic520533](../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic520533/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/power_supply/linear_regulator/mic520533/sparkfun/spar_605436/README.md) | U1 MIC5205-3.3V (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C2 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/programming/reset/sparkfun/spar_605436/README.md) | S1 SWITCH-MOMENTARY-2SMD-REDUNDANT (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/indicator/activity/sparkfun/spar_6b1106/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R4 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/indicator/status/power/sparkfun/spar_605436/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328P_TQFP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_605436/README.md) | U2 ATMEGA328P_TQFP (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/analog/capacitor/sparkfun/spar_605436/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_605436/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_8cdc26/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/analog/resistor/sparkfun/spar_605436/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_605436_b11](../../navigation/functional_block/analog/resistor/sparkfun/spar_605436_b11/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/clock/resonator/sparkfun/spar_605436/README.md) | Y1 4MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_605436/README.md) | U3 FT232RLSSOP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/connector/battery/sparkfun/spar_605436/README.md) | J1 JST_2MM_MALE (unmatched) |
| [B15 · Additional analog inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/connector/header/sparkfun/spar_605436/README.md) | [JP5 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_605436_b16](../../navigation/functional_block/connector/header/sparkfun/spar_605436_b16/README.md) | [JP6 M03LOCK Female](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B17 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_605436_b17](../../navigation/functional_block/connector/header/sparkfun/spar_605436_b17/README.md) | [JP3 M12LOCK_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B18 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_605436_b18](../../navigation/functional_block/connector/header/sparkfun/spar_605436_b18/README.md) | [JP2 M15LOCK_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |
| [B19 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/connector/usb/sparkfun/spar_605436/README.md) | JP1 USBPCB (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 takes UART, DTR and reset. JP3 exposes SPI and analog inputs, JP5 adds A6 and A7. JP6 repeats UART after R5/R6. The FT232 and 4 MHz AVR use different supply connections.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 147 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Additional analog inputs | A6 and A7 extend the A0 to A5 row on JP3. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | UART serial | Connect serial transmit and receive lines · Exposes GND, RXI, TXO · connects to U2 ATMEGA328P_TQFP |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, A4, A5, D10 and more · connects to U2 ATMEGA328P_TQFP |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | UART serial | Connect serial transmit and receive lines · Exposes 3.3V, 5V, D2, D3, D4, D5, D6 and more · connects to U2 ATMEGA328P_TQFP / C4 0.1uF |
<!-- catalogue-blocks:end -->
