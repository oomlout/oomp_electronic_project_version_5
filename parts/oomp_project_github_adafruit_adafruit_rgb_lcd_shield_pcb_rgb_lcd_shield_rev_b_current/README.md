# Adafruit RGB LCD Shield Rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 16 eligible references (18.8%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 38 footprints. The last render placed 3 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RED0 | 1 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BLUE0 | 220 | 0805-NO | No supported OOMP component family could be inferred. |
| DOWN0 | 6mm | 6MMX6MM_TACTILE_SMT | Component family was inferred, but package size was not. |
| E$1 | — | PCBFEAT-REV-040 | No supported OOMP component family could be inferred. |
| GRN0 | 330 | 0805-NO | No supported OOMP component family could be inferred. |
| IC1 | MCP23017SS | SSOP28 | No supported OOMP component family could be inferred. |
| LEFT0 | 6mm | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| RESET0 | 6mm | 6MMX6MM_TACTILE_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| RIGHT0 | 6mm | 6MMX6MM_TACTILE_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | 6mm | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| TM1 | 10K | RTRIM3314J | No supported OOMP component family could be inferred. |
| U1 | ARDUINOR3-NOIOREF-NOTEXT | ARDUINOR3-NOTEXT-NOIOREF | No supported OOMP component family could be inferred. |
| U$1 | HD44780LCD_RGBLONGPINS | LCD1602-RGB | No supported OOMP component family could be inferred. |
| UP0 | 6mm | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **105 DRC violations** (34 errors and 71 warnings) and **22 unconnected items**. 13 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-LCD-shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [i2c](../../navigation/board_pattern/display_shield/i2c/README.md) / [adafruit](../../navigation/board_pattern/display_shield/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="RGB LCD Shield Rev B modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RGB character LCD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_c12fa0](../../navigation/functional_block/display/panel/adafruit/adaf_c12fa0/README.md) | U$1 HD44780LCD_RGBLONGPINS (unmatched) · TM1 10K (unmatched) · [RED0 220](https://oom.lt/electronic_resistor_0805_220_ohm) · GRN0 330 (unmatched) · BLUE0 220 (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_c12fa0](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_c12fa0/README.md) | [R1 4.7K](https://oom.lt/electronic_resistor_0805_4700_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0805_4700_ohm) · SJ1 SOLDERJUMPER_2WAY (unmatched) |
| [B3 · Mcp23017](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [mcp23017](../../navigation/functional_block/communication/io_expander/mcp23017/README.md) / [adafruit](../../navigation/functional_block/communication/io_expander/mcp23017/adafruit/README.md) / [adaf_c12fa0](../../navigation/functional_block/communication/io_expander/mcp23017/adafruit/adaf_c12fa0/README.md) | IC1 MCP23017SS (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c12fa0](../../navigation/functional_block/configuration/strap/adafruit/adaf_c12fa0/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_c12fa0_b5](../../navigation/functional_block/configuration/strap/adafruit/adaf_c12fa0_b5/README.md) | SJ3 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_c12fa0](../../navigation/functional_block/connector/arduino/adafruit/adaf_c12fa0/README.md) | U1 ARDUINOR3-NOIOREF-NOTEXT (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c12fa0](../../navigation/functional_block/input/switch/adafruit/adaf_c12fa0/README.md) | DOWN0 6mm (unmatched) |
| [B8 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c12fa0_b8](../../navigation/functional_block/input/switch/adafruit/adaf_c12fa0_b8/README.md) | LEFT0 6mm (unmatched) |
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c12fa0_b9](../../navigation/functional_block/input/switch/adafruit/adaf_c12fa0_b9/README.md) | RESET0 6mm (unmatched) |
| [B10 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c12fa0_b10](../../navigation/functional_block/input/switch/adafruit/adaf_c12fa0_b10/README.md) | RIGHT0 6mm (unmatched) |
| [B11 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c12fa0_b11](../../navigation/functional_block/input/switch/adafruit/adaf_c12fa0_b11/README.md) | SELECT0 6mm (unmatched) |
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e2667&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_c12fa0_b12](../../navigation/functional_block/input/switch/adafruit/adaf_c12fa0_b12/README.md) | UP0 6mm (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 drives RGB through three resistors and reads five keys on GPA0–4. Check SJ1 for VDDIO and SJ2/3 for the bus.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 118 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B6) | Arduino LCD control | SCL and SDA control the LCD expander alongside reset and the supply rails. |
<!-- catalogue-blocks:end -->
