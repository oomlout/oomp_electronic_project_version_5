# i2cspilcdbackpack

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_backpack_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_backpack_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **9 of 15 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 23 footprints. The last render placed 9 component models. Check model coverage for Q1, IC2, C1, CONTRAST0, IC1, J1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R6, R7 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | A_3216-18R | The exact normalized component is not present in the OOMP parts directory. |
| CONTRAST0 | 10K | TC33X | No supported OOMP component family could be inferred. |
| IC1 | MCP2300X/SO | SO18W | No supported OOMP component family could be inferred. |
| IC2 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| J1 | 1X5 | 3.5MM-5P | No supported OOMP component family could be inferred. |
| Q1 | -NPN-SOT23-BECMMBT2222ALT1 | SOT23-BEC | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **163 DRC violations** (9 errors and 154 warnings) and **16 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-I2C-SPI-LCD-Backpack-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_backpack_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [lcd](../../navigation/board_pattern/display/lcd/README.md) / [example_0011](../board_pattern_display_lcd/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="I2C SPI LCD Backpack modules">](oomp_normalized/presentation/module_square.svg)

[Io expander](#circuit-1) | [Mode](#circuit-2) | [Pullups · I²C](#circuit-3) | [Backlight](#circuit-4) | [Potentiometer](#circuit-5) | [Power and data header](#circuit-6) | [Terminal](#circuit-7) | [Shift register](#circuit-8) | [VCC rail bypass](#circuit-9)

<a name="circuit-1"></a>
### Io expander · IC1 · MCP2300X/SO

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Io expander · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [example_0001](../functional_block_communication_io_expander/example/example_0001/README.md) | IC1 MCP2300X/SO (unmatched) · A0 SJ (unmatched) · A1 SJ (unmatched) · A2 SJ (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R1 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Mode · SPI0 · SJ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Mode · SPI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0044](../functional_block_configuration_mode/example/example_0044/README.md) | SPI0 SJ (unmatched) · [R6 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Pullups · I²C · R5 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0082](../functional_block_communication_i2c_pullups/example/example_0082/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0805_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0805_4700_ohm) |

<a name="circuit-4"></a>
### Backlight · Q1 · -NPN-SOT23-BECMMBT2222ALT1

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [npn_low_side](../../navigation/functional_block/drive/backlight/npn_low_side/README.md) / [example_0002](../functional_block_drive_backlight_npn_low_side/example/example_0002/README.md) | Q1 -NPN-SOT23-BECMMBT2222ALT1 (unmatched) · [R7 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### Potentiometer · CONTRAST0 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Potentiometer · CONTRAST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0008](../functional_block_analog_potentiometer/example/example_0008/README.md) | CONTRAST0 10K (unmatched) |

<a name="circuit-6"></a>
### Power and data header · JP1 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1256](../functional_block_connector_header/example/example_1256/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 PINHD-1X16](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-7"></a>
### Terminal · J1 · 1X5

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0146](../functional_block_connector_terminal/example/example_0146/README.md) | J1 1X5 (unmatched) |

<a name="circuit-8"></a>
### Shift register · IC2 · 74LS595D

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Shift register · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0003](../functional_block_logic_shift_register/example/example_0003/README.md) | IC2 74LS595D (unmatched) |

<a name="circuit-9"></a>
### VCC rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0797](../functional_block_power_supply_bypass/example/example_0797/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B10 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0798](../functional_block_power_supply_bypass/example/example_0798/README.md) | C1 10uF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CLOCK and DATA feed both ICs. SPI0 can ground IC1 /RST and IC2 G together. J1 is a 3.5 mm terminal footprint. Link and population states unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 86 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Four-bit LCD | DB4–7, E and RS are shared by IC1 and IC2. Pin 3 reaches contrast. Pin 16 reaches Q1. Pins 7–10 open. |
<!-- catalogue-blocks:end -->
