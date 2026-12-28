# Hardware/RGB Matrix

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

OOMP matched **35 of 44 eligible references (79.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6, C10 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25 | 24 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| IC1 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC2 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC3 | AVR-MEGA8-AI | TQFP32-08 | No supported OOMP component family could be inferred. |
| IC4 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| JP3 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U3 | 16 MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |
| ULN2803 | ULN2803SOICW | SO18L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_Matrix_Serial_Interface_RGB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_matrix_serial_interface_rgb_rgb_matrix_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [matrix](../../navigation/board_pattern/lighting/matrix/README.md) / [example_0006](../board_pattern_lighting_matrix/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RGB Matrix modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0293/README.md) · [In-system programming](../interface_programming_isp/example/example_0023/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0023/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0238/README.md) |

[Shift register](#circuit-1) | [Microcontroller](#circuit-2) | [Darlington array](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Crystal](#circuit-6) | [SPI header](#circuit-7) | [Matrix rows 5–8 header](#circuit-8) | [VCC rail bypass](#circuit-9) | [Debug port](#circuit-10)

<a name="circuit-1"></a>
### Shift register · 3 × 74LS595D

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Shift register · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0011](../functional_block_logic_shift_register/example/example_0011/README.md) | IC1 74LS595D (unmatched) · [R10 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R11 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R14 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R16 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R17 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B2 · Shift register · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0012](../functional_block_logic_shift_register/example/example_0012/README.md) | IC2 74LS595D (unmatched) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R3 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B3 · Shift register · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0013](../functional_block_logic_shift_register/example/example_0013/README.md) | IC4 74LS595D (unmatched) · [R18 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R19 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R20 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R21 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R22 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R23 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R24 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R25 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-2"></a>
### Microcontroller · IC3 · AVR-MEGA8-AI

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega8](../../navigation/functional_block/controller/microcontroller/atmega8/README.md) / [example_0002](../functional_block_controller_microcontroller_atmega8/example/example_0002/README.md) | IC3 AVR-MEGA8-AI (unmatched) |

<a name="circuit-3"></a>
### Darlington array · ULN2803 · ULN2803SOICW

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Darlington array · ULN2803](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [darlington_array](../../navigation/functional_block/drive/darlington_array/README.md) / [example_0004](../functional_block_drive_darlington_array/example/example_0004/README.md) | ULN2803 ULN2803SOICW (unmatched) |

<a name="circuit-4"></a>
### Capacitor · 3 × 0.1uF · 2 × 0.1uf

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1059](../functional_block_analog_capacitor/example/example_1059/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1059](../functional_block_analog_capacitor/example/example_1059/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1059](../functional_block_analog_capacitor/example/example_1059/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1440](../functional_block_analog_capacitor/example/example_1440/README.md) | [C3 0.1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1441](../functional_block_analog_capacitor/example/example_1441/README.md) | [C4 0.1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1470](../functional_block_analog_rail_bias/example/example_1470/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Crystal · U3 · 16 MHz

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0160](../functional_block_clock_crystal/example/example_0160/README.md) | U3 16 MHz (unmatched) |

<a name="circuit-7"></a>
### SPI header · 2 × 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2479](../functional_block_connector_header/example/example_2479/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP4 M06LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · SPI header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2904](../functional_block_connector_header/example/example_2904/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP3 M06SMD (unmatched) |

<a name="circuit-8"></a>
### Matrix rows 5–8 header · 2 × 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Matrix rows 5–8 header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2480](../functional_block_connector_header/example/example_2480/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 M16LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B16 · Matrix rows 1–4 header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2481](../functional_block_connector_header/example/example_2481/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M16LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-9"></a>
### VCC rail bypass · 2 × 10uF · 47uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · VCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B18 · VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B19 · VCC rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0936](../functional_block_power_supply_bypass/example/example_0936/README.md) | C8 47uF (unmatched) |

<a name="circuit-10"></a>
### Debug port · U2 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Debug port · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a89e9f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0042](../functional_block_programming_debug_port/example/example_0042/README.md)<br>U2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | U2 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 cascades to IC2 and IC4. ULN2803 sinks eight rows. JP3 and JP4 split the two SPI data directions.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 217 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | SPI feed | MOSI, SCK and CS reach IC3. MISO is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | SPI return | MISO, SCK and CS reach IC3. MOSI is on JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | Matrix rows 5–8 | ROW5 to ROW8 reach ULN2803. Twelve RGB columns use the shift-register resistor paths. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Matrix rows 1–4 | ROW1 to ROW4 reach ULN2803. Twelve RGB columns use the shift-register resistor paths. |
| [U2](oomp_normalized/presentation/functional_blocks.html#B20) | AVR programming | MISO, MOSI, SCK and RST reach IC3. Supply and ground complete the ISP row. |
<!-- catalogue-blocks:end -->
