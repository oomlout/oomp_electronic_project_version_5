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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_driver](../../navigation/board_pattern/display_driver/README.md) / [led_matrix](../../navigation/board_pattern/display_driver/led_matrix/README.md) / [sparkfun](../../navigation/board_pattern/display_driver/led_matrix/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="RG Medium Matrix modules">](oomp_normalized/presentation/module_square.svg)

[Controller](#controller-blocks) | [Drive](#drive-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · AVR-MEGA8-AI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega8](../../navigation/functional_block/controller/microcontroller/atmega8/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega8/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/controller/microcontroller/atmega8/sparkfun/spar_f1478a/README.md) | IC3 AVR-MEGA8-AI (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · uln2803](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [uln2803](../../navigation/functional_block/drive/low_side_transistor/uln2803/README.md) / [sparkfun](../../navigation/functional_block/drive/low_side_transistor/uln2803/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/drive/low_side_transistor/uln2803/sparkfun/spar_f1478a/README.md) | ULN1 uln2803 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/clock/resonator/sparkfun/spar_f1478a/README.md) | U3 16MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Matrix SPI input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/connector/header/sparkfun/spar_f1478a/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B5 · Matrix SPI return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f1478a_b5](../../navigation/functional_block/connector/header/sparkfun/spar_f1478a_b5/README.md) | JP3 M06SMD (unmatched) |
| [B6 · Green matrix lines](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f1478a_b6](../../navigation/functional_block/connector/header/sparkfun/spar_f1478a_b6/README.md) | [JP1 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B7 · Red matrix lines](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f1478a_b7](../../navigation/functional_block/connector/header/sparkfun/spar_f1478a_b7/README.md) | [JP2 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Shift register](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [sparkfun](../../navigation/functional_block/logic/shift_register/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/logic/shift_register/sparkfun/spar_f1478a/README.md) | IC1 74LS595D (unmatched) |
| [B9 · Shift register](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [sparkfun](../../navigation/functional_block/logic/shift_register/sparkfun/README.md) / [spar_f1478a_b9](../../navigation/functional_block/logic/shift_register/sparkfun/spar_f1478a_b9/README.md) | IC2 74LS595D (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f1478a/README.md) | [C3 .1uf](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f1478a_b11](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f1478a_b11/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f1478a_b12](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f1478a_b12/README.md) | [C4 0.1uf](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f1478a_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f1478a_b13/README.md) | [C6 0.1uf](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_66f9ca](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_66f9ca/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_66f9ca](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_66f9ca/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_079796_b22](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_079796_b22/README.md) | C7 47uF (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/programming/isp/sparkfun/spar_f1478a/README.md) | U2 AVR_SPI_PRG_6PTH (unmatched) |
| [B18 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f1478a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_f1478a](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_f1478a/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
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
