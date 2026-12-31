# Adafruit DC+Stepper Wing

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 22 eligible references (59.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 34 footprints. The last render placed 7 component models. Check model coverage for X6, MPOWER0, X1, MS1, C5, X4, LED1, IC3, R10, C4, U2, IC1, X2, Q1, SW1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C10 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1, IC3 | 2 | [`electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el`](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| MPOWER0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R4 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, nominal geometry. Representative family only. | unmatched |
| U2 | 1 | [`electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118`](https://oom.lt/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 47uF/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| C5 | 47uF+/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| Q1 | AON7401 | POWERDI3333 | Numbered PCB contacts differ from catalogue pins. Check tabs and exposed pads. |
| R10 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| X1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X4 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X6 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **186 DRC violations** (28 errors and 158 warnings) and **35 unconnected items**. 14 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-DC-Stepper-Motor-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_feather_wing_pcb_adafruit_dc_stepper_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [motor](../../navigation/board_pattern/drive/motor/README.md) / [example_0022](../board_pattern_drive_motor/example/example_0022/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit DC+Stepper Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0853/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0129/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0699/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0777/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0770/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Resistor network](#circuit-1) | [Indicator](#circuit-2) | [Motor](#circuit-3) | [Pwm](#circuit-4) | [Address](#circuit-5) | [Strap](#circuit-6) | [GPIO header](#circuit-7) | [GPIO header](#circuit-8) | [Terminal](#circuit-9) | [Switch](#circuit-10) | [VCC rail bypass](#circuit-11) | [+12V rail bypass](#circuit-12) | [MOSFET](#circuit-13)

<a name="circuit-1"></a>
### Resistor network · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0265](../functional_block_configuration_resistor_network/example/example_0265/README.md) | [R9 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B2 · Resistor network · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0266](../functional_block_configuration_resistor_network/example/example_0266/README.md) | R10 10K (unmatched) |

<a name="circuit-2"></a>
### Indicator · LED1 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0120](../functional_block_indicator_status_power/example/example_0120/README.md) | [LED1 Green](https://oom.lt/electronic_led_0805_green) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Motor · 2 × TB6612FNG

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Motor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [example_0008](../functional_block_drive_motor_tb6612/example/example_0008/README.md)<br>↳ Local bypass · C6 10uF · VCC to GND | [IC1 TB6612FNG](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · Motor · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [example_0009](../functional_block_drive_motor_tb6612/example/example_0009/README.md)<br>↳ Local bypass · C10 10uF · VCC to GND (inferred, 2.37 mm) | [IC3 TB6612FNG](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) |
| [B22 · Local bypass for IC3 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Pwm · U2 · PCA9685

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pwm · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [pwm](../../navigation/functional_block/drive/pwm/README.md) / [pca9685](../../navigation/functional_block/drive/pwm/pca9685/README.md) / [example_0005](../functional_block_drive_pwm_pca9685/example/example_0005/README.md) | [U2 PCA9685](https://oom.lt/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118) |

<a name="circuit-5"></a>
### Address · 2 × SOLDERJUMPERREFLOW_NOPASTE

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0113](../functional_block_configuration_address/example/example_0113/README.md) | A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B8 · Address · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0114](../functional_block_configuration_address/example/example_0114/README.md) | A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

<a name="circuit-6"></a>
### Strap · 3 × SOLDERJUMPERREFLOW_NOPASTE

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · A2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0345](../functional_block_configuration_strap/example/example_0345/README.md) | A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B10 · Strap · A3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0346](../functional_block_configuration_strap/example/example_0346/README.md) | A3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B11 · Strap · A4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0347](../functional_block_configuration_strap/example/example_0347/README.md) | A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

<a name="circuit-7"></a>
### GPIO header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0028](../functional_block_connector_feather/example/example_0028/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-8"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1095](../functional_block_connector_header/example/example_1095/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B14 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1096](../functional_block_connector_header/example/example_1096/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-9"></a>
### Terminal · 4 × TERMBLOCK_1X2 · 1X2-3.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Terminal · MPOWER0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0131](../functional_block_connector_terminal/example/example_0131/README.md) | [MPOWER0 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · Terminal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0132](../functional_block_connector_terminal/example/example_0132/README.md) | X1 TERMBLOCK_1X2 (unmatched) |
| [B17 · Terminal · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0133](../functional_block_connector_terminal/example/example_0133/README.md) | X2 TERMBLOCK_1X2 (unmatched) |
| [B18 · Terminal · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0134](../functional_block_connector_terminal/example/example_0134/README.md) | X4 TERMBLOCK_1X2 (unmatched) |
| [B19 · Terminal · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0135](../functional_block_connector_terminal/example/example_0135/README.md) | X6 TERMBLOCK_1X2 (unmatched) |

<a name="circuit-10"></a>
### Switch · SW1 · SWITCH_TACT_SMT4.6X2.8

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0358](../functional_block_input_switch/example/example_0358/README.md) | [SW1 SWITCH_TACT_SMT4.6X2.8](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-11"></a>
### VCC rail bypass · C2 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0154](../functional_block_power_supply_bypass/example/example_0154/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-12"></a>
### +12V rail bypass · 47uF+/16v · 47uF/16v

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · +12V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0715](../functional_block_power_supply_bypass/example/example_0715/README.md) | C5 47uF+/16v (unmatched) |
| [B24 · +12V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0716](../functional_block_power_supply_bypass/example/example_0716/README.md) | C4 47uF/16v (unmatched) |

<a name="circuit-13"></a>
### MOSFET · Q1 · AON7401

| Circuit and taxonomy | Components |
|---|---|
| [B25 · MOSFET · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6f34a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [example_0006](../functional_block_power_supply_mosfet/example/example_0006/README.md) | [Q1 AON7401](https://oom.lt/electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon7401) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 drives IC1 on PWM8–13 and IC3 on PWM2–7. Q1 separates the external motor input from +12V. Verify polarity and links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 191 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B12) | Feather motor control | SCL and SDA address U2. VCC and ground accompany the control pair. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | I²C access | SCL and SDA reach U2 and R10. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Feather signal row | SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1. |
<!-- catalogue-blocks:end -->
