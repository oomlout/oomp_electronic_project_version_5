# Hardware/Serial LCD Backpack v28

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 11 eligible references (27.3%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 16 footprints. The last render placed 3 component models. Check model coverage for R1, JP4, C1, R2, Q1, IC1, Y1, U$1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CAP0402-CAP | 0402-CAP | The component value could not be normalized into an OOMP ID. |
| IC1 | PIC16F88-SSOP | SSOP20 | No supported OOMP component family could be inferred. |
| JP4 | M03SCREW_LOCK | SCREWTERMINAL-3.5MM-3_LOCK.007S | No supported OOMP component family could be inferred. |
| Q1 | TRANSISTOR_PNPSMD | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | RESISTOR0402-RES | 0402-RES | The component value could not be normalized into an OOMP ID. |
| R2 | TRIMPOTSMD | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| U$1 | PIC-ICSP-MINI | PIC-ICSP-MINI | No supported OOMP component family could be inferred. |
| Y1 | RESONATORSMD | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Enabled_LCD_Backpack)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [lcd](../../navigation/board_pattern/display/lcd/README.md) / [example_0001](../board_pattern_display_lcd/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Serial LCD Backpack modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0085/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Backlight](#circuit-1) | [Microcontroller](#circuit-2) | [Trimmer](#circuit-3) | [Resonator](#circuit-4) | [Power and data header](#circuit-5) | [Power and data header](#circuit-6) | [Data only header](#circuit-7) | [Terminal](#circuit-8) | [Debug port](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### Backlight · Q1 · TRANSISTOR_PNPSMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0040](../functional_block_drive_backlight/example/example_0040/README.md) | Q1 TRANSISTOR_PNPSMD (unmatched) · R1 RESISTOR0402-RES (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · IC1 · PIC16F88-SSOP

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [pic16f88](../../navigation/functional_block/controller/microcontroller/pic16f88/README.md) / [example_0001](../functional_block_controller_microcontroller_pic16f88/example/example_0001/README.md)<br>↳ Local bypass · C1 CAP0402-CAP · VCC to GND (inferred, 3.14 mm) | IC1 PIC16F88-SSOP (unmatched) |
| [B9 · Local bypass for IC1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0969](../functional_block_power_supply_bypass/example/example_0969/README.md) | C1 CAP0402-CAP (unmatched) |

<a name="circuit-3"></a>
### Trimmer · R2 · TRIMPOTSMD

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Trimmer · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [example_0005](../functional_block_analog_trimmer/example/example_0005/README.md) | R2 TRIMPOTSMD (unmatched) |

<a name="circuit-4"></a>
### Resonator · Y1 · RESONATORSMD

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [three_pad](../../navigation/functional_block/clock/resonator/three_pad/README.md) / [example_0003](../functional_block_clock_resonator_three_pad/example/example_0003/README.md) | Y1 RESONATORSMD (unmatched) |

<a name="circuit-5"></a>
### Power and data header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1480](../functional_block_connector_header/example/example_1480/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-6"></a>
### Power and data header · JP1 · 6 pads

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1481](../functional_block_connector_header/example/example_1481/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | [JP1 M06LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### Data only header · JP2 · 6 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1482](../functional_block_connector_header/example/example_1482/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 M06LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### Terminal · JP4 · M03SCREW_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Terminal · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0162](../functional_block_connector_terminal/example/example_0162/README.md) | JP4 M03SCREW_LOCK (unmatched) |

<a name="circuit-9"></a>
### Debug port · U$1 · PIC-ICSP-MINI

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Debug port · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0020](../functional_block_programming_debug_port/example/example_0020/README.md) | U$1 PIC-ICSP-MINI (unmatched) |

<a name="circuit-10"></a>
### Test contacts · TP1 · TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16803c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0561](../functional_block_test_contact/example/example_0561/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

PIC16F88 RX reaches JP3 and JP4. TX is open. RB1/SDA and RB4/SCL drive LCD data nets. Y1 centre returns to GND. Passive values unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 57 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Serial LCD receive | RX reaches PIC RB2/RX and JP4. No TX contact. VCC and GND supply the backpack. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | LCD control and contrast | E, R/W and RS reach RA0, RA3 and RA1. CONTRAST reaches R2 wiper between VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | LCD data and lighting | D4–7 reach RB0, RB1, RB3 and RB4. BL+ comes from Q1 collector. Pin 1 is GND. |
<!-- catalogue-blocks:end -->
