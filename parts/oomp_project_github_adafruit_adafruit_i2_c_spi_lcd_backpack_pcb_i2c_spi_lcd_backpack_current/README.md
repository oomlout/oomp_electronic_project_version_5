# i2cspilcdbackpack

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_backpack_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_spi_lcd_backpack_pcb_i2c_spi_lcd_backpack_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 15 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 23 footprints. The last render placed 9 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="I2C SPI LCD Backpack modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LCD expander](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [adafruit](../../navigation/functional_block/communication/io_expander/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/communication/io_expander/adafruit/adaf_fa8031/README.md) | IC1 MCP2300X/SO (unmatched) · A0 SJ (unmatched) · A1 SJ (unmatched) · A2 SJ (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R1 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Clock and data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_fa8031/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0805_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0805_4700_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LCD interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/configuration/mode/adafruit/adaf_fa8031/README.md) | SPI0 SJ (unmatched) · [R6 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LCD lighting](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [npn_low_side](../../navigation/functional_block/drive/backlight/npn_low_side/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/npn_low_side/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/drive/backlight/npn_low_side/adafruit/adaf_fa8031/README.md) | Q1 -NPN-SOT23-BECMMBT2222ALT1 (unmatched) · [R7 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [adafruit](../../navigation/functional_block/analog/potentiometer/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/analog/potentiometer/adafruit/adaf_fa8031/README.md) | CONTRAST0 10K (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Four-bit LCD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/connector/header/adafruit/adaf_fa8031/README.md) | [JP1 PINHD-1X16](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B7 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/connector/terminal/adafruit/adaf_fa8031/README.md) | J1 1X5 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Shift register](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [adafruit](../../navigation/functional_block/logic/shift_register/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/logic/shift_register/adafruit/adaf_fa8031/README.md) | IC2 74LS595D (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa8031&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031_b10](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031_b10/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_3216_10_micro_farad) (candidate) |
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
