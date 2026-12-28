# board/pico-dev/pico-dev

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_u2if_pico_dev_pico_dev_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_u2if_pico_dev_pico_dev_current/data/interactivehtmlbom/ibom.html) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 36 eligible references (25.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 36 footprints. The last render placed 4 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| D2 | LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| J1 | MODE | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | SWD | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | AN0_GP26 | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J4 | AN1_GP27 | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | I2C0 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J6 | I2C0 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | I2C0 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J8 | UART0 | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J9 | SPI0 | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J10 | SPI0 | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J11 | GPIO | Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J12 | SPI1/GPIO | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J13 | +3.3V | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J14 | +5V | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J15 | GND | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J16 | GND | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J17 | +3.3V | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J18 | GPIO | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | SW_RST | Button_Switch_THT:SW_PUSH_6mm_H4.3mm | No supported OOMP component family could be inferred. |
| SW2 | SW_GP9 | Button_Switch_THT:SW_PUSH_6mm_H4.3mm | No supported OOMP component family could be inferred. |
| SW3 | SW_GP8 | Button_Switch_THT:SW_PUSH_6mm_H4.3mm | No supported OOMP component family could be inferred. |
| U1 | Pico | MCU_RaspberryPi_and_Boards:RPi_Pico_SMD_TH | No supported OOMP component family could be inferred. |
| U2 | SSD1306_I2C | oled_ssd1306:ssd1306_I2c | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that not applicable: PCB-only source project. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **93 DRC violations** (6 errors and 87 warnings) and **0 unconnected items**. 27 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/u2if)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_u2if_pico_dev_pico_dev_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="pico dev modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Unresolved](#unresolved-blocks) | [Display](#display-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0258](../functional_block_power_supply_bypass/example/example_0258/README.md) | C1 CP (unmatched) |
| [B2 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0259](../functional_block_power_supply_bypass/example/example_0259/README.md) | C2 CP (unmatched) |
| [B3 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0260](../functional_block_power_supply_bypass/example/example_0260/README.md) | C3 CP (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0074](../functional_block_analog_diode/example/example_0074/README.md) | [D1 SS14](https://oom.lt/electronic_diode_schottky_sod_123_ss14) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0150](../functional_block_analog_rail_bias/example/example_0150/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0151](../functional_block_analog_rail_bias/example/example_0151/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0152](../functional_block_analog_rail_bias/example/example_0152/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0130](../functional_block_indicator_status/example/example_0130/README.md) | D2 LED (unmatched) · [R4 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0267](../functional_block_connector_header/example/example_0267/README.md) | J1 MODE (unmatched) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0282](../functional_block_connector_header/example/example_0282/README.md) | J10 SPI0 (unmatched) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0283](../functional_block_connector_header/example/example_0283/README.md) | J11 GPIO (unmatched) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0284](../functional_block_connector_header/example/example_0284/README.md) | J12 SPI1/GPIO (unmatched) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0268](../functional_block_connector_header/example/example_0268/README.md) | J13 +3.3V (unmatched) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0269](../functional_block_connector_header/example/example_0269/README.md) | J14 +5V (unmatched) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0270](../functional_block_connector_header/example/example_0270/README.md) | J15 GND (unmatched) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0271](../functional_block_connector_header/example/example_0271/README.md) | J16 GND (unmatched) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0272](../functional_block_connector_header/example/example_0272/README.md) | J17 +3.3V (unmatched) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0273](../functional_block_connector_header/example/example_0273/README.md) | J18 GPIO (unmatched) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0274](../functional_block_connector_header/example/example_0274/README.md) | J2 SWD (unmatched) |
| [B17 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0275](../functional_block_connector_header/example/example_0275/README.md) | J3 AN0_GP26 (unmatched) |
| [B18 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0276](../functional_block_connector_header/example/example_0276/README.md) | J4 AN1_GP27 (unmatched) |
| [B19 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0277](../functional_block_connector_header/example/example_0277/README.md) | J5 I2C0 (unmatched) |
| [B20 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0278](../functional_block_connector_header/example/example_0278/README.md) | J6 I2C0 (unmatched) |
| [B21 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0279](../functional_block_connector_header/example/example_0279/README.md) | J7 I2C0 (unmatched) |
| [B22 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0280](../functional_block_connector_header/example/example_0280/README.md) | J8 UART0 (unmatched) |
| [B23 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0281](../functional_block_connector_header/example/example_0281/README.md) | J9 SPI0 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0096](../functional_block_input_switch/example/example_0096/README.md) | SW1 SW_RST (unmatched) |
| [B28 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0097](../functional_block_input_switch/example/example_0097/README.md) | SW2 SW_GP9 (unmatched) |
| [B29 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0098](../functional_block_input_switch/example/example_0098/README.md) | SW3 SW_GP8 (unmatched) |

### Unresolved blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0013](../functional_block_unresolved_device/example/example_0013/README.md) | U1 Pico (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Panel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=308c4f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0010](../functional_block_display_panel/example/example_0010/README.md) | U2 SSD1306_I2C (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 Pico and U2 SSD1306_I2C share this layout. J3 and J4 carry analog input labels. Distinguish the pico-dev-v2 source.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 139 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->
