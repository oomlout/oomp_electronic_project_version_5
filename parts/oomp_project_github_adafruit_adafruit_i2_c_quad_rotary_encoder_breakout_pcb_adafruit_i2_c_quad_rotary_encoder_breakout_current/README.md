# Adafruit I2C Quad Rotary Encoder Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **24 of 35 eligible references (68.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 82 other references. The PCB contains 78 footprints. The last render placed 20 component models. Check model coverage for IC1, CONN4, CONN3, LED3, LED1, LED2, LED4. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R6, R7, R8, R9 | 9 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN3 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| CONN4 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| ENC1 | ENCODER_PLUS_SWITCH_PEC11_BOURNS | PEC11+SWITCH | No supported OOMP component family could be inferred. |
| ENC2 | ENCODER_PLUS_SWITCH_PEC11_BOURNS | PEC11+SWITCH | No supported OOMP component family could be inferred. |
| ENC3 | ENCODER_PLUS_SWITCH_PEC11_BOURNS | PEC11+SWITCH | No supported OOMP component family could be inferred. |
| ENC4 | ENCODER_PLUS_SWITCH_PEC11_BOURNS | PEC11+SWITCH | No supported OOMP component family could be inferred. |
| IC1 | ATTINY8X7-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED2 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED3 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED4 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **246 DRC violations** (40 errors and 206 warnings) and **53 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-I2C-Quad-Rotary-Encoder-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_c_quad_rotary_encoder_breakout_pcb_adafruit_i2_c_quad_rotary_encoder_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [encoder](../../navigation/board_pattern/input/encoder/README.md) / [example_0002](../board_pattern_input_encoder/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit I2 C Quad Rotary Encoder Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0147/README.md) · [UPDI](../interface_programming_updi/example/example_0012/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0045/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0060/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0103/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0122/README.md) |

[Addressable LED](#circuit-1) | [Address](#circuit-2) | [I²C · JST SH](#circuit-3) | [Indicator](#circuit-4) | [Activity](#circuit-5) | [Pullups · I²C](#circuit-6) | [Microcontroller](#circuit-7) | [Rail bias](#circuit-8) | [Rotary encoder](#circuit-9) | [VCC rail bypass](#circuit-10) | [Updi bias](#circuit-11)

<a name="circuit-1"></a>
### Addressable LED · LED1 · WS2812B_SK6812E

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0008](../functional_block_indicator_addressable_led/example/example_0008/README.md) | LED1 WS2812B_SK6812E (unmatched) · LED2 WS2812B_SK6812E (unmatched) · LED3 WS2812B_SK6812E (unmatched) · LED4 WS2812B_SK6812E (unmatched) |

<a name="circuit-2"></a>
### Address · 3 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Address · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0013](../functional_block_configuration_address/example/example_0013/README.md) | A0 SOLDERJUMPERCLOSED (unmatched) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Address · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0014](../functional_block_configuration_address/example/example_0014/README.md) | A1 SOLDERJUMPERCLOSED (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Address · A2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0015](../functional_block_configuration_address/example/example_0015/README.md) | A2 SOLDERJUMPERCLOSED (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### I²C · JST SH · CONN3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C · JST SH · CONN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0032](../functional_block_connector_i2c_stemma_qt/example/example_0032/README.md)<br>CONN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>CONN4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [updi](../../navigation/functional_block/connector/updi/README.md) / [header](../../navigation/functional_block/connector/updi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/updi/header/2_54_mm/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [updi](../../navigation/functional_block/connector/updi/README.md) / [header](../../navigation/functional_block/connector/updi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/updi/header/2_54_mm/README.md) | CONN3 STEMMA_I2C_QTRA (unmatched) · CONN4 STEMMA_I2C_QTRA (unmatched) · [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · [JP5 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-4"></a>
### Indicator · D2 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0093](../functional_block_indicator_status_power/example/example_0093/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0038](../functional_block_indicator_activity/example/example_0038/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Pullups · I²C · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0044](../functional_block_communication_i2c_pullups/example/example_0044/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Microcontroller · IC1 · ATTINY8X7-MU

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny8](../../navigation/functional_block/controller/microcontroller/attiny8/README.md) / [example_0002](../functional_block_controller_microcontroller_attiny8/example/example_0002/README.md) | IC1 ATTINY8X7-MU (unmatched) |

<a name="circuit-8"></a>
### Rail bias · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0098](../functional_block_analog_rail_bias/example/example_0098/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Rotary encoder · 4 × ENCODER_PLUS_SWITCH_PEC11_BOURNS

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rotary encoder · ENC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0001](../functional_block_input_rotary_encoder/example/example_0001/README.md) | ENC1 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
| [B12 · Rotary encoder · ENC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0002](../functional_block_input_rotary_encoder/example/example_0002/README.md) | ENC2 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
| [B13 · Rotary encoder · ENC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0003](../functional_block_input_rotary_encoder/example/example_0003/README.md) | ENC3 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |
| [B14 · Rotary encoder · ENC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0004](../functional_block_input_rotary_encoder/example/example_0004/README.md) | ENC4 ENCODER_PLUS_SWITCH_PEC11_BOURNS (unmatched) |

<a name="circuit-10"></a>
### VCC rail bypass · 4 × 1uF · 2 × 10uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0679](../functional_block_power_supply_bypass/example/example_0679/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0734](../functional_block_power_supply_bypass/example/example_0734/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B19 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0734](../functional_block_power_supply_bypass/example/example_0734/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · VCC rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0734](../functional_block_power_supply_bypass/example/example_0734/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B21 · VCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0734](../functional_block_power_supply_bypass/example/example_0734/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-11"></a>
### Updi bias · R7 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Updi bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=209126&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [updi_bias](../../navigation/functional_block/programming/updi_bias/README.md) / [example_0001](../functional_block_programming_updi_bias/example/example_0001/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP5 repeat UPDI and INT. ENC1 to ENC4 map to ROT0 through ROT3, each with independent A, B and switch contacts. R2 biases NEO_IN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 135 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | I²C access + UPDI programming | Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC1 ATTINY8X7-MU / JP5 HEADER-1X670MIL |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B5) | I²C access + UPDI programming | Exposes GND, INT, SCL, SDA, UPDI, VCC · connects to IC1 ATTINY8X7-MU / JP1 HEADER-1X670MIL |
<!-- catalogue-blocks:end -->
