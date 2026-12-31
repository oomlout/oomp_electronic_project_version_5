# Hardware/Qwiic_Alphanumeric_Display

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 46 footprints. The last render placed 9 component models. Check model coverage for L1, D2, J5, J4, IC1, U2, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4, J5 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) | Vertical Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| R2, R3 | 2 | [`electronic_resistor_0603_39000_ohm`](https://oom.lt/electronic_resistor_0603_39000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| IC1 | VK16K33VK16K33 | VK16K33 | No supported OOMP component family could be inferred. |
| L1 | 4.7µH | INDUCTOR_4.7UH | Component family was inferred, but package size was not. |
| U1 | Alphanumeric Display | SILSMART_DISPLAY | No supported OOMP component family could be inferred. |
| U2 | XC9140 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Alphanumeric_Display_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [alphanumeric](../../navigation/board_pattern/display/alphanumeric/README.md) / [example_0001](../board_pattern_display_alphanumeric/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Alphanumeric Display modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0212/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0051/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0093/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0189/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0123/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0161/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Address](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Led driver](#circuit-5) | [Segment](#circuit-6) | [3.3V rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U2 · XC9140

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0011](../functional_block_power_supply_switching_converter_boost/example/example_0011/README.md)<br>↳ Local bypass · C3 4.7uF · 3.3V to GND (inferred, 1.88 mm)<br>↳ Output bypass · C4 10uF · 5V to GND | U2 XC9140 (unmatched) · L1 4.7µH (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B9 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1173](../functional_block_power_supply_bypass/example/example_1173/README.md) | [C3 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Address · D2 · 250mA/100V

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Address · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0166](../functional_block_configuration_address/example/example_0166/README.md) | D2 250mA/100V (unmatched) · [R2 39k](https://oom.lt/electronic_resistor_0603_39000_ohm) · A1 JUMPER-SMT_2_NO_SILK (unmatched) · [R3 39k](https://oom.lt/electronic_resistor_0603_39000_ohm) · A0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-3"></a>
### I²C · JST · J4 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0049](../functional_block_connector_i2c_qwiic/example/example_0049/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J4 Vertical Qwiic Connector](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) · [J5 Vertical Qwiic Connector](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) · [J3 I2C_STANDARD_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R4 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0146](../functional_block_communication_i2c_pullups/example/example_0146/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-5"></a>
### Led driver · IC1 · VK16K33VK16K33

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Led driver · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [vk16k33](../../navigation/functional_block/display/led_driver/vk16k33/README.md) / [example_0001](../functional_block_display_led_driver_vk16k33/example/example_0001/README.md) | IC1 VK16K33VK16K33 (unmatched) |

<a name="circuit-6"></a>
### Segment · U1 · Alphanumeric Display

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Segment · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [example_0009](../functional_block_display_segment/example/example_0009/README.md) | U1 Alphanumeric Display (unmatched) |

<a name="circuit-7"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1321](../functional_block_power_supply_bypass/example/example_1321/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1020](../functional_block_power_supply_bypass/example/example_1020/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 LX connects to L1 from 3.3V. The 5V output supplies IC1. COM_A feeds A0 and A1 options via D2. Check I2C0 before assuming pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 84 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Alphanumeric I²C | SCL and SDA reach IC1, J4 and J5. Check I2C0 for pull-ups to 3.3V. |
<!-- catalogue-blocks:end -->
