# RPi-Display_Bplus_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **16 of 49 eligible references (32.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 60 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C5, C6, C7, C8 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_47_ohm`](https://oom.lt/electronic_resistor_0603_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9, R10 | 3 | [`electronic_resistor_0603_3900_ohm`](https://oom.lt/electronic_resistor_0603_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 2u | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 2u | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| CTS0 | PAD-1.27-NC | PAD-1.27X2.54_NC | Component family was inferred, but package size was not. |
| DTR0 | PAD-1.27-NC | PAD-1.27X2.54_NC | Component family was inferred, but package size was not. |
| GND0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| GND.0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| GPIO0 | FH12-40S-0.5SH | FH12-40S-0.5SH | No supported OOMP component family could be inferred. |
| IC1 | ADS7846 | SSOP16 | No supported OOMP component family could be inferred. |
| IC2 | 24LC32A | SOT23-5 | No supported OOMP component family could be inferred. |
| IM0 | JUMPER3-NOCREAM | JUMPER3_NC | No supported OOMP component family could be inferred. |
| IM1 | JUMPER3-NOCREAM | JUMPER3_NC | No supported OOMP component family could be inferred. |
| IO24-RS0 | JUMPER2-NOCREAM | JUMPER2_NC | No supported OOMP component family could be inferred. |
| LCD0 | MI0283QT-11 | MI0283QT11 | No supported OOMP component family could be inferred. |
| MISO0 | JUMPER2-NOCREAM | JUMPER2_NC | No supported OOMP component family could be inferred. |
| MOSI0 | JUMPER2-NOCREAM | JUMPER2_NC | No supported OOMP component family could be inferred. |
| NC1 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| NC2 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| Q1 | N-CHN | MICRO3 | Component family was inferred, but package size was not. |
| RPI0 | RPI | RPI_B+ | PCB pad count or mounting type conflicts with the inferred part. |
| RX0 | PAD-1.27-NC | PAD-1.27X2.54_NC | Component family was inferred, but package size was not. |
| SCK0 | JUMPER2-NOCREAM | JUMPER2_NC | No supported OOMP component family could be inferred. |
| SCL0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| SDA0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| SW1 | SWITCH-PTS840P | SW_PTS840P | No supported OOMP component family could be inferred. |
| SW2 | SWITCH-PTS840P | SW_PTS840P | No supported OOMP component family could be inferred. |
| SW3 | SWITCH-PTS840P | SW_PTS840P | No supported OOMP component family could be inferred. |
| TX0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| U1 | TS5204-3V3 | SOT23 | No supported OOMP component family could be inferred. |
| UNK3V3-VREF0 | JUMPER2-NOCREAM | JUMPER2_NC | No supported OOMP component family could be inferred. |
| UNK5V-3V3 | JUMPER3-NOCREAM | JUMPER3_NC | No supported OOMP component family could be inferred. |
| VCC0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| VCC.0 | PAD-1.27-NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| WP0 | JUMPER2-NOCREAM | JUMPER2_NC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/RPi-Display)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0044](../board_pattern_display_tft/example/example_0044/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RPi-Display_Bplus_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1042/README.md) · [SPI](../interface_digital_spi/example/example_0450/README.md) · [UART](../interface_digital_uart/example/example_0540/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0032/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0938/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0835/README.md) |

[Pi host and expansion](#circuit-1) | [MI0283QT panel](#circuit-2) | [ADS7846 touch](#circuit-3) | [HAT identification](#circuit-4) | [PWM backlight](#circuit-5) | [TS5204 supply](#circuit-6) | [Service pads](#circuit-7) | [Three buttons](#circuit-8)

<a name="circuit-1"></a>
### Pi host and expansion · RPI0 · RPI

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pi host and expansion · RPI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [raspberry_pi](../../navigation/functional_block/connector/raspberry_pi/README.md) / [example_0010](../functional_block_connector_raspberry_pi/example/example_0010/README.md) | RPI0 RPI (unmatched) · GPIO0 FH12-40S-0.5SH (unmatched) · MOSI0 JUMPER2-NOCREAM (unmatched) · MISO0 JUMPER2-NOCREAM (unmatched) · SCK0 JUMPER2-NOCREAM (unmatched) |

<a name="circuit-2"></a>
### MI0283QT panel · LCD0 · MI0283QT-11

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MI0283QT panel · LCD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [tft](../../navigation/functional_block/display/tft/README.md) / [example_0004](../functional_block_display_tft/example/example_0004/README.md) | LCD0 MI0283QT-11 (unmatched) · IM0 JUMPER3-NOCREAM (unmatched) · IM1 JUMPER3-NOCREAM (unmatched) · IO24-RS0 JUMPER2-NOCREAM (unmatched) · [C6 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### ADS7846 touch · IC1 · ADS7846

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ADS7846 touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [touch](../../navigation/functional_block/interface/touch/README.md) / [example_0004](../functional_block_interface_touch/example/example_0004/README.md)<br>↳ Local bypass · C8 100n · +3V3 to GND | IC1 ADS7846 (unmatched) · UNK3V3-VREF0 JUMPER2-NOCREAM (unmatched) · [R7 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · [C5 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### HAT identification · IC2 · 24LC32A

| Circuit and taxonomy | Components |
|---|---|
| [B4 · HAT identification · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0033](../functional_block_memory_eeprom/example/example_0033/README.md) | IC2 24LC32A (unmatched) · [R8 3k9](https://oom.lt/electronic_resistor_0603_3900_ohm) · [R9 3k9](https://oom.lt/electronic_resistor_0603_3900_ohm) · [R10 3k9](https://oom.lt/electronic_resistor_0603_3900_ohm) · WP0 JUMPER2-NOCREAM (unmatched) |

<a name="circuit-5"></a>
### PWM backlight · R1 · 47

| Circuit and taxonomy | Components |
|---|---|
| [B5 · PWM backlight · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [driver](../../navigation/functional_block/driver/README.md) / [led](../../navigation/functional_block/driver/led/README.md) / [example_0005](../functional_block_driver_led/example/example_0005/README.md) | [R1 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R2 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R3 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R4 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R5 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R6 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · Q1 N-CHN (unmatched) |

<a name="circuit-6"></a>
### TS5204 supply · U1 · TS5204-3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · TS5204 supply · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0006/README.md) | U1 TS5204-3V3 (unmatched) · C1 2u (unmatched) · [C2 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C4 2u (unmatched) · [C7 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Service pads · UNK5V-3V3 · 3 pads

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Service pads · UNK5V-3V3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0061](../functional_block_connector_header_power_data/example/example_0061/README.md)<br>UNK5V-3V3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | UNK5V-3V3 JUMPER3-NOCREAM (unmatched) · SDA0 PAD-1.27-NC (unmatched) · SCL0 PAD-1.27-NC (unmatched) · VCC0 PAD-1.27-NC (unmatched) · VCC.0 PAD-1.27-NC (unmatched) · GND0 PAD-1.27-NC (unmatched) · GND.0 PAD-1.27-NC (unmatched) · TX0 PAD-1.27-NC (unmatched) · RX0 PAD-1.27-NC (unmatched) · CTS0 PAD-1.27-NC (unmatched) · NC1 PAD-1.27-NC (unmatched) · NC2 PAD-1.27-NC (unmatched) · DTR0 PAD-1.27-NC (unmatched) |

<a name="circuit-8"></a>
### Three buttons · SW1 · SWITCH-PTS840P

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Three buttons · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0766](../functional_block_input_switch/example/example_0766/README.md) | SW1 SWITCH-PTS840P (unmatched) · SW2 SWITCH-PTS840P (unmatched) · SW3 SWITCH-PTS840P (unmatched) |

### Circuit diagrams

[Pi host and expansion](oomp_normalized/presentation/modules/B1.svg) · [MI0283QT panel](oomp_normalized/presentation/modules/B2.svg) · [ADS7846 touch](oomp_normalized/presentation/modules/B3.svg) · [HAT identification](oomp_normalized/presentation/modules/B4.svg) · [PWM backlight](oomp_normalized/presentation/modules/B5.svg) · [TS5204 supply](oomp_normalized/presentation/modules/B6.svg) · [Service pads](oomp_normalized/presentation/modules/B7.svg) · [Three buttons](oomp_normalized/presentation/modules/B8.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Raspberry Pi 40-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_raspberry_pi_40_pin.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at cfaa0ba1c4](https://github.com/watterott/RPi-Display/tree/cfaa0ba1c45d2493d1c1b6d4ec2a68555bffa40e) · [Source manifest](../../config/part_details/oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 16 placements, 0 missing models and 0 placements to review. 33 footprints remain unmatched.

Original design from [watterott/RPi-Display](https://github.com/watterott/RPi-Display). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Raspberry Pi display with SPI panel, resistive touch controller, identification EEPROM and three buttons.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 238 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the panel mode, SPI jumpers and EEPROM write protection.
<!-- catalogue-blocks:end -->
