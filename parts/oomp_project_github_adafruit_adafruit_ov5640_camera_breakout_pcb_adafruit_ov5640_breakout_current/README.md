# Adafruit OV5640 Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 28 eligible references (82.1%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 73 other references. The PCB contains 64 footprints. The last render placed 21 component models. Check model coverage for OSC1, U2, U1, X1, JP2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C9, C10, C11, C12, C13 | 7 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| FB1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R4, R5, R6 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$17 | 2 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | PINHD-2X9-BIG | 2X09-BIG | No supported OOMP component family could be inferred. |
| OSC1 | 24MHz 3.3V Oscillator | OSC_3.2X2.5MM | No supported OOMP component family could be inferred. |
| U1 | TLV74315 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | TLV74328 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | CAMERA_OV2640 | OV2640FSL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **178 DRC violations** (45 errors and 133 warnings) and **45 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-OV5640-Camera-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [camera](../../navigation/board_pattern/interface/camera/README.md) / [example_0001](../board_pattern_interface_camera/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit OV5640 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0378/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0173/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0324/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0213/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0226/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0288/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0128/README.md) |

**Still to verify** · PCB legend and project identify OV5640 but X1 uses CAMERA_OV2640 and OV2640FSL. Confirm module and connector pinout against the intended variant.

[Oscillator](#circuit-1) | [Pullups · I²C](#circuit-2) | [Linear regulator](#circuit-3) | [Linear regulator](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Clock select](#circuit-7) | [Pulldown](#circuit-8) | [Address](#circuit-9) | [Strap](#circuit-10) | [Camera](#circuit-11) | [Data only header](#circuit-12) | [I²C header](#circuit-13) | [Status](#circuit-14) | [3.3V rail bypass](#circuit-15) | [Ferrite](#circuit-16) | [Reset bias](#circuit-17) | [Test contacts](#circuit-18)

<a name="circuit-1"></a>
### Oscillator · OSC1 · 24MHz 3.3V Oscillator

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Oscillator · OSC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [example_0001](../functional_block_clock_oscillator/example/example_0001/README.md) | OSC1 24MHz 3.3V Oscillator (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0030](../functional_block_communication_i2c_pullups/example/example_0030/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U1 · TLV74315

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [tlv743](../../navigation/functional_block/power_supply/linear_regulator/tlv743/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md)<br>↳ Input bypass · C11 10uF · 3.3V to GND<br>↳ Output bypass · C10 10uF · 1.5V to GND<br>↳ Output bypass · C13 10uF · 1.5V to GND<br>↳ Output bypass · C7 0.1uF · 1.5V to GND<br>↳ Output bypass · C8 1.0uF · 1.5V to GND | U1 TLV74315 (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U2 · TLV74328

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [tlv743](../../navigation/functional_block/power_supply/linear_regulator/tlv743/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_tlv743/example/example_0002/README.md)<br>↳ Input bypass · C2 10uF · 3.3V to GND<br>↳ Output bypass · C3 10uF · 2.8V to GND<br>↳ Output bypass · C5 0.1uF · 2.8V to GND<br>↳ Output bypass · C9 10uF · 2.8V to GND | U2 TLV74328 (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · 0.1uF · 22pF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0180](../functional_block_analog_capacitor/example/example_0180/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0181](../functional_block_analog_capacitor/example/example_0181/README.md) | [C6 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-6"></a>
### Rail bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0264](../functional_block_analog_rail_bias/example/example_0264/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Clock select · SJ1 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Clock select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [clock_select](../../navigation/functional_block/configuration/clock_select/README.md) / [example_0001](../functional_block_configuration_clock_select/example/example_0001/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-8"></a>
### Pulldown · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pulldown · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0005](../functional_block_configuration_pulldown/example/example_0005/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Address · SJ2 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Address · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0034](../functional_block_configuration_address/example/example_0034/README.md) | SJ2 SOLDERJUMPER (unmatched) |

<a name="circuit-10"></a>
### Strap · SJ3 · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0141](../functional_block_configuration_strap/example/example_0141/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-11"></a>
### Camera · X1 · CAMERA_OV2640

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Camera · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [camera](../../navigation/functional_block/connector/camera/README.md) / [example_0001](../functional_block_connector_camera/example/example_0001/README.md) | X1 CAMERA_OV2640 (unmatched) |

<a name="circuit-12"></a>
### Data only header · JP1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0469](../functional_block_connector_header/example/example_0469/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-13"></a>
### I²C header · JP2 · 2 × 9 · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0470](../functional_block_connector_header/example/example_0470/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/i2c/header/2_54_mm/dual_row/README.md) | JP2 PINHD-2X9-BIG (unmatched) |

<a name="circuit-14"></a>
### Status · D1 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Status · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0137](../functional_block_indicator_status/example/example_0137/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) |

<a name="circuit-15"></a>
### 3.3V rail bypass · C12 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 3.3V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0408](../functional_block_power_supply_bypass/example/example_0408/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-16"></a>
### Ferrite · FB1 · ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0030](../functional_block_power_supply_ferrite/example/example_0030/README.md) | [FB1 ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) |

<a name="circuit-17"></a>
### Reset bias · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0028](../functional_block_programming_reset_bias/example/example_0028/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-18"></a>
### Test contacts · TP1 · TESTPOINTROUND1.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b44ab&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0163](../functional_block_test_contact/example/example_0163/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

OV5640 title conflicts with OV2640 symbol. Confirm module and pinout. SJ1 selects XCLK. JP2 exposes DATA2 to DATA9. SJ2 straps DATA1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 115 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

PCB legend and project identify OV5640 but X1 uses CAMERA_OV2640 and OV2640FSL. Confirm module and connector pinout against the intended variant.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Camera subset | Even data lines 2 to 8, SDA, HSYNC, PWDN and EXT_XCLK. SCL is separate. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Camera interface | DATA2 to DATA9, SDA/SCL, PCLK, both syncs, PWDN and reset reach X1. EXT_XCLK uses SJ1. |

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
<!-- catalogue-blocks:end -->
