# board/pico-dev-v2/pico-dev

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_u2if_pico_dev_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_u2if_pico_dev_current/data/interactivehtmlbom/ibom.html) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 45 eligible references (28.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 45 footprints. The last render placed 7 component models. Check model coverage for U2, SW1, J18, J1, U1, J5, J6, J7, J8, J9, J10, J12, J13, J14, J15, J16, J17, D1, SW2, SW3, C1, J20, Q1, J3, J19, J22, J23, C2, C3, C4, C5, J2, J21, JP1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R5, R6 | 5 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_1206_470_ohm`](https://oom.lt/electronic_resistor_1206_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CP | Capacitor_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C2 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| C4 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| C5 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| J1 | MODE | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | SWD | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | ANALOG | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | I2C0 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J6 | I2C0 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | I2C0 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J8 | UART0 | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J9 | SPI0 | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J10 | SPI0 | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J12 | SPI1/GPIO | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J13 | +3.3V | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J14 | +5V | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J15 | GND | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J16 | GND | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J17 | +3.3V | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J18 | GPIO | Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J19 | I2S | Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J20 | GPIO | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J21 | RGB | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J22 | I2C1 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J23 | I2C1 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| JP1 | LCD_POWER | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | RESET | Button_Switch_THT:SW_PUSH_6mm_H4.3mm | No supported OOMP component family could be inferred. |
| SW2 | SW_GP9 | Button_Switch_THT:SW_PUSH_6mm_H4.3mm | No supported OOMP component family could be inferred. |
| SW3 | SW_GP8 | Button_Switch_THT:SW_PUSH_6mm_H4.3mm | No supported OOMP component family could be inferred. |
| U1 | Pico | MCU_RaspberryPi_and_Boards:RPi_Pico_SMD_TH | No supported OOMP component family could be inferred. |
| U2 | SSD1306_I2C | oled_ssd1306:ssd1306_I2c | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that not applicable: PCB-only source project. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **117 DRC violations** (7 errors and 110 warnings) and **0 unconnected items**. 33 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/u2if)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_u2if_pico_dev_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0032](../board_pattern_unclassified_pcb_only/example/example_0032/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="pico dev modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0919/README.md) · [UART](../interface_digital_uart/example/example_0470/README.md) · [SWD](../interface_programming_swd/example/example_0141/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0749/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0830/README.md) |

**Still to verify** · Obtain the matching schematic for the recorded upstream design and compare every terminal group.

[+5V rail bypass](#circuit-1) | [+3V3 rail bypass](#circuit-2) | [Diode](#circuit-3) | [Status](#circuit-4) | [Data only header](#circuit-5) | [SPI header](#circuit-6) | [GPIO header](#circuit-7) | [Power header](#circuit-8) | [Return only header](#circuit-9) | [Power and data header](#circuit-10) | [SWD header](#circuit-11) | [I²C header](#circuit-12) | [UART header](#circuit-13) | [Header](#circuit-14) | [MOSFET](#circuit-15) | [Rail bias](#circuit-16) | [Reset](#circuit-17) | [Switch](#circuit-18) | [Device](#circuit-19) | [Panel](#circuit-20)

<a name="circuit-1"></a>
### +5V rail bypass · C1 · CP

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · +5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0743](../functional_block_power_supply_bypass/example/example_0743/README.md) | C1 CP (unmatched) |

<a name="circuit-2"></a>
### +3V3 rail bypass · 4 × CP

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · +3V3 rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0744](../functional_block_power_supply_bypass/example/example_0744/README.md) | C2 CP (unmatched) |
| [B3 · +3V3 rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0745](../functional_block_power_supply_bypass/example/example_0745/README.md) | C3 CP (unmatched) |
| [B4 · +3V3 rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0746](../functional_block_power_supply_bypass/example/example_0746/README.md) | C4 CP (unmatched) |
| [B5 · +3V3 rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0747](../functional_block_power_supply_bypass/example/example_0747/README.md) | C5 CP (unmatched) |

<a name="circuit-3"></a>
### Diode · D1 · SS14

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0278](../functional_block_analog_diode/example/example_0278/README.md) | [D1 SS14](https://oom.lt/electronic_diode_schottky_sod_123_ss14) |

<a name="circuit-4"></a>
### Status · D2 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Status · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0346](../functional_block_indicator_status/example/example_0346/README.md) | [D2 LED](https://oom.lt/electronic_led_1206) · [R4 470](https://oom.lt/electronic_resistor_1206_470_ohm) |

<a name="circuit-5"></a>
### Data only header · 2 pads · 2.54 mm · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1151](../functional_block_connector_header/example/example_1151/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J1 MODE (unmatched) |
| [B20 · Data only header · J21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1162](../functional_block_connector_header/example/example_1162/README.md)<br>J21 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J21 RGB (unmatched) |

<a name="circuit-6"></a>
### SPI header · 2 × 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · SPI header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1172](../functional_block_connector_header/example/example_1172/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J10 SPI0 (unmatched) |
| [B28 · SPI header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1170](../functional_block_connector_header/example/example_1170/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J9 SPI0 (unmatched) |

<a name="circuit-7"></a>
### GPIO header · 6 pads · 2.54 mm · 5 pads · 2.54 mm + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B10 · GPIO header · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1152](../functional_block_connector_header/example/example_1152/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J12 SPI1/GPIO (unmatched) |
| [B16 · GPIO header · J18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1158](../functional_block_connector_header/example/example_1158/README.md)<br>J18 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J18 GPIO (unmatched) |
| [B19 · GPIO header · J20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1161](../functional_block_connector_header/example/example_1161/README.md)<br>J20 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J20 GPIO (unmatched) |

<a name="circuit-8"></a>
### Power header · 3 × 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · J13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1153](../functional_block_connector_header/example/example_1153/README.md)<br>J13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J13 +3.3V (unmatched) |
| [B12 · Power header · J14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1154](../functional_block_connector_header/example/example_1154/README.md)<br>J14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J14 +5V (unmatched) |
| [B15 · Power header · J17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1157](../functional_block_connector_header/example/example_1157/README.md)<br>J17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J17 +3.3V (unmatched) |

<a name="circuit-9"></a>
### Return only header · 2 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Return only header · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1155](../functional_block_connector_header/example/example_1155/README.md)<br>J15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J15 GND (unmatched) |
| [B14 · Return only header · J16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1156](../functional_block_connector_header/example/example_1156/README.md)<br>J16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J16 GND (unmatched) |

<a name="circuit-10"></a>
### Power and data header · 5 pads · 2.54 mm · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power and data header · J19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1159](../functional_block_connector_header/example/example_1159/README.md)<br>J19 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J19 I2S (unmatched) |
| [B23 · Power and data header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1165](../functional_block_connector_header/example/example_1165/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J3 ANALOG (unmatched) |

<a name="circuit-11"></a>
### SWD header · J2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · SWD header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1160](../functional_block_connector_header/example/example_1160/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J2 SWD (unmatched) |

<a name="circuit-12"></a>
### I²C header · 5 × 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · I²C header · J22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1163](../functional_block_connector_header/example/example_1163/README.md)<br>J22 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J22 I2C1 (unmatched) |
| [B22 · I²C header · J23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1164](../functional_block_connector_header/example/example_1164/README.md)<br>J23 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J23 I2C1 (unmatched) |
| [B24 · I²C header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1166](../functional_block_connector_header/example/example_1166/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J5 I2C0 (unmatched) |
| [B25 · I²C header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1167](../functional_block_connector_header/example/example_1167/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J6 I2C0 (unmatched) |
| [B26 · I²C header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1168](../functional_block_connector_header/example/example_1168/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J7 I2C0 (unmatched) |

<a name="circuit-13"></a>
### UART header · J8 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · UART header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1169](../functional_block_connector_header/example/example_1169/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J8 UART0 (unmatched) |

<a name="circuit-14"></a>
### Header · JP1 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1171](../functional_block_connector_header/example/example_1171/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP1 LCD_POWER (unmatched) |

<a name="circuit-15"></a>
### MOSFET · Q1 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · MOSFET · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0001](../functional_block_level_translation_mosfet/example/example_0001/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |

<a name="circuit-16"></a>
### Rail bias · 5 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0642](../functional_block_analog_rail_bias/example/example_0642/README.md) | [R1 10k](https://oom.lt/electronic_resistor_1206_10000_ohm) |
| [B32 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0643](../functional_block_analog_rail_bias/example/example_0643/README.md) | [R2 10k](https://oom.lt/electronic_resistor_1206_10000_ohm) |
| [B33 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0644](../functional_block_analog_rail_bias/example/example_0644/README.md) | [R3 10k](https://oom.lt/electronic_resistor_1206_10000_ohm) |
| [B34 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0645](../functional_block_analog_rail_bias/example/example_0645/README.md) | [R5 10k](https://oom.lt/electronic_resistor_1206_10000_ohm) |
| [B35 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0646](../functional_block_analog_rail_bias/example/example_0646/README.md) | [R6 10k](https://oom.lt/electronic_resistor_1206_10000_ohm) |

<a name="circuit-17"></a>
### Reset · SW1 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0086](../functional_block_programming_reset/example/example_0086/README.md) | SW1 RESET (unmatched) |

<a name="circuit-18"></a>
### Switch · SW_GP9 · SW_GP8

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0383](../functional_block_input_switch/example/example_0383/README.md) | SW2 SW_GP9 (unmatched) |
| [B38 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0384](../functional_block_input_switch/example/example_0384/README.md) | SW3 SW_GP8 (unmatched) |

<a name="circuit-19"></a>
### Device · U1 · Pico

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Device · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0018](../functional_block_unresolved_device/example/example_0018/README.md) | U1 Pico (unmatched) |

<a name="circuit-20"></a>
### Panel · U2 · SSD1306_I2C

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Panel · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0045](../functional_block_display_panel/example/example_0045/README.md) | U2 SSD1306_I2C (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

This pico-dev-v2 layout has SW1 RESET and J18 GPIO. Keep its 41 BOM rows separate from the 32-row pico-dev.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

40 blocks · 167 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->
