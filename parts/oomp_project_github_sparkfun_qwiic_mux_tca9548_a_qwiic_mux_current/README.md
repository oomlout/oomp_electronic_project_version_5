# Hardware/Qwiic Mux

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **46 of 49 eligible references (93.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 111 other references. The PCB contains 94 footprints. The last render placed 41 component models. Check model coverage for J3, J21, J2, U2. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4, C5, C6, C7, C8, C9 | 8 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J8, J9, J10, J23, J24, J25, J26 | 8 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| J21 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18 | 18 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R19, R20, R21, R22 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R24 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | SMD | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J3 | SMD | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| U2 | PCA9548A | TSSOP28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Mux_TCA9548A)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c_multiplexer](../../navigation/board_pattern/interface/i2c_multiplexer/README.md) / [example_0003](../board_pattern_interface_i2c_multiplexer/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Mux modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0269/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0066/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0037/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0120/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0201/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0233/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0087/README.md) |

[Pullups · I²C](#circuit-1) | [I²C · JST](#circuit-2) | [Qwiic · I²C](#circuit-3) | [Indicator](#circuit-4) | [Address bias](#circuit-5) | [Multiplexer · I²C](#circuit-6) | [Address](#circuit-7) | [Data only header](#circuit-8) | [3.3V rail bypass](#circuit-9) | [Reset bias](#circuit-10)

<a name="circuit-1"></a>
### Pullups · I²C · 9 × 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0162](../functional_block_communication_i2c_pullups/example/example_0162/README.md) | [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0164](../functional_block_communication_i2c_pullups/example/example_0164/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B3 · Pullups · I²C · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0165](../functional_block_communication_i2c_pullups/example/example_0165/README.md) | [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B4 · Pullups · I²C · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0166](../functional_block_communication_i2c_pullups/example/example_0166/README.md) | [R11 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R12 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B5 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0167](../functional_block_communication_i2c_pullups/example/example_0167/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B6 · Pullups · I²C · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0168](../functional_block_communication_i2c_pullups/example/example_0168/README.md) | [R13 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B7 · Pullups · I²C · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0169](../functional_block_communication_i2c_pullups/example/example_0169/README.md) | [R15 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R16 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Pullups · I²C · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0170](../functional_block_communication_i2c_pullups/example/example_0170/README.md) | [R17 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R18 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B18 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0163](../functional_block_communication_i2c_pullups/example/example_0163/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP4 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-2"></a>
### I²C · JST · 8 × 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0063](../functional_block_connector_i2c_qwiic/example/example_0063/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B10 · I²C · JST · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0064](../functional_block_connector_i2c_qwiic/example/example_0064/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J10 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B11 · I²C · JST · J23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0065](../functional_block_connector_i2c_qwiic/example/example_0065/README.md)<br>J23 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J23 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B12 · I²C · JST · J24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0066](../functional_block_connector_i2c_qwiic/example/example_0066/README.md)<br>J24 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J24 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B13 · I²C · JST · J25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0067](../functional_block_connector_i2c_qwiic/example/example_0067/README.md)<br>J25 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J25 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B14 · I²C · JST · J26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0068](../functional_block_connector_i2c_qwiic/example/example_0068/README.md)<br>J26 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J26 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B15 · I²C · JST · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0069](../functional_block_connector_i2c_qwiic/example/example_0069/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J8 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B16 · I²C · JST · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0070](../functional_block_connector_i2c_qwiic/example/example_0070/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J9 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-3"></a>
### Qwiic · I²C · J2 · SMD

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Qwiic · I²C · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0071](../functional_block_connector_i2c_qwiic/example/example_0071/README.md) | J2 SMD (unmatched) · J3 SMD (unmatched) |

<a name="circuit-4"></a>
### Indicator · D2 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0311](../functional_block_indicator_status_power/example/example_0311/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R24 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Address bias · 3 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Address bias · R19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0051](../functional_block_configuration_address_bias/example/example_0051/README.md) | [R19 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B21 · Address bias · R20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0052](../functional_block_configuration_address_bias/example/example_0052/README.md) | [R20 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B22 · Address bias · R21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0053](../functional_block_configuration_address_bias/example/example_0053/README.md) | [R21 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Multiplexer · I²C · U2 · PCA9548A

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Multiplexer · I²C · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [multiplexer](../../navigation/functional_block/communication/i2c/multiplexer/README.md) / [pca9548a](../../navigation/functional_block/communication/i2c/multiplexer/pca9548a/README.md) / [example_0001](../functional_block_communication_i2c_multiplexer_pca9548a/example/example_0001/README.md) | U2 PCA9548A (unmatched) |

<a name="circuit-7"></a>
### Address · 3 × JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Address · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0174](../functional_block_configuration_address/example/example_0174/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B25 · Address · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0267](../functional_block_configuration_address/example/example_0267/README.md) | JP2 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B26 · Address · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0266](../functional_block_configuration_address/example/example_0266/README.md) | JP3 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-8"></a>
### Data only header · J21 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Data only header · J21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1803](../functional_block_connector_header/example/example_1803/README.md)<br>J21 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J21 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### 3.3V rail bypass · 8 × 1.0uF · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B28 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B30 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B31 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B32 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B33 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B34 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B35 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B36 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-10"></a>
### Reset bias · R22 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Reset bias · R22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40c8f9&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0095](../functional_block_programming_reset_bias/example/example_0095/README.md) | [R22 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2/J3 share MAIN_SDA and MAIN_SCL. JP4 gates the upstream pulls. JP1 to JP3 select ADR2 down to ADR0. J21 reaches reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 140 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J21](oomp_normalized/presentation/functional_blocks.html#B27) | Mux reset | RST reaches U2 and R22 to 3.3V. |
<!-- catalogue-blocks:end -->
