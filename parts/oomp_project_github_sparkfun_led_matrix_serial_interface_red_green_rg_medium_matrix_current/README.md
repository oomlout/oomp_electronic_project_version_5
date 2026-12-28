# Hardware/RG_Medium_Matrix-v11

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

OOMP matched **10 of 18 eligible references (55.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| IC1 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC2 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC3 | AVR-MEGA8-AI | TQFP32-08 | No supported OOMP component family could be inferred. |
| JP3 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U3 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |
| ULN1 | uln2803 | SO18L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_Matrix_Serial_Interface_RedGreen)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_driver](../../navigation/board_pattern/display_driver/README.md) / [led_matrix](../../navigation/board_pattern/display_driver/led_matrix/README.md) / [example_0001](../board_pattern_display_driver_led_matrix/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RG Medium Matrix modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0419/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0858/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0341/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Microcontroller](#circuit-1) | [Low side transistor](#circuit-2) | [Resonator](#circuit-3) | [SPI header](#circuit-4) | [Green matrix lines header](#circuit-5) | [Shift register](#circuit-6) | [VCC rail bypass](#circuit-7) | [Isp](#circuit-8) | [Reset bias](#circuit-9)

<a name="circuit-1"></a>
### Microcontroller · IC3 · AVR-MEGA8-AI

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega8](../../navigation/functional_block/controller/microcontroller/atmega8/README.md) / [example_0003](../functional_block_controller_microcontroller_atmega8/example/example_0003/README.md) | IC3 AVR-MEGA8-AI (unmatched) |

<a name="circuit-2"></a>
### Low side transistor · ULN1 · uln2803

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Low side transistor · ULN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [uln2803](../../navigation/functional_block/drive/low_side_transistor/uln2803/README.md) / [example_0001](../functional_block_drive_low_side_transistor_uln2803/example/example_0001/README.md) | ULN1 uln2803 (unmatched) |

<a name="circuit-3"></a>
### Resonator · U3 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resonator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0041](../functional_block_clock_resonator/example/example_0041/README.md) | U3 16MHz (unmatched) |

<a name="circuit-4"></a>
### SPI header · 2 × 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2903](../functional_block_connector_header/example/example_2903/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B5 · SPI header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2904](../functional_block_connector_header/example/example_2904/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP3 M06SMD (unmatched) |

<a name="circuit-5"></a>
### Green matrix lines header · 2 × 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Green matrix lines header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2905](../functional_block_connector_header/example/example_2905/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B7 · Red matrix lines header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2906](../functional_block_connector_header/example/example_2906/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-6"></a>
### Shift register · 2 × 74LS595D

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Shift register · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0014](../functional_block_logic_shift_register/example/example_0014/README.md) | IC1 74LS595D (unmatched) |
| [B9 · Shift register · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0015](../functional_block_logic_shift_register/example/example_0015/README.md)<br>↳ Local bypass · C6 0.1uf · VCC to GND (inferred, 1.91 mm) | IC2 74LS595D (unmatched) |
| [B13 · Local bypass for IC2 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1412](../functional_block_power_supply_bypass/example/example_1412/README.md) | [C6 0.1uf](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### VCC rail bypass · 2 × 10uF · .1uf + 3 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1409](../functional_block_power_supply_bypass/example/example_1409/README.md) | [C3 .1uf](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B11 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1410](../functional_block_power_supply_bypass/example/example_1410/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B12 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1411](../functional_block_power_supply_bypass/example/example_1411/README.md) | [C4 0.1uf](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · VCC rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B15 · VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B16 · VCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0936](../functional_block_power_supply_bypass/example/example_0936/README.md) | C7 47uF (unmatched) |

<a name="circuit-8"></a>
### Isp · U2 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Isp · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0030](../functional_block_programming_isp/example/example_0030/README.md) | U2 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-9"></a>
### Reset bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0170](../functional_block_programming_reset_bias/example/example_0170/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC3 drives the ULN1 row array and two cascaded registers. RST belongs to IC3 pad 29, U2 pad 5 and R1 pad 1. JP3 and JP4 carry VCC separately. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 143 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B4) | Matrix SPI input | MOSI, SCK and CS reach IC3. Pins 5 and 6 carry VCC. MISO is on JP3. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Matrix SPI return | MISO, SCK and CS reach IC3. Pins 1 and 2 carry VCC. MOSI is on JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Green matrix lines | IC2 G1 to G8 and ULN1 ROW_1 to ROW_4 reach this row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Red matrix lines | IC1 R1 to R8 and ULN1 ROW_5 to ROW_8 reach this row. |
<!-- catalogue-blocks:end -->
