# Adafruit LoRa Radio Bonnet with OLED

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **19 of 24 eligible references (79.2%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C8, C9 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| SW1, SW2, SW3 | 3 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC5 | APX803 | SOT23 | No supported OOMP component family could be inferred. |
| LCD1 | OLED 128x32 | UG-2832HSWEG02_WRAPUNDER | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| U4 | RFM69/9x | RFMHCW_SMT | No supported OOMP component family could be inferred. |
| X1 | uFL/SMA | SMA_EDGELAUNCH_UFL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Radio-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [lora](../../navigation/board_pattern/radio/lora/README.md) / [example_0006](../board_pattern_radio_lora/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Lo Ra Radio Bonnet with OLED modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0961/README.md) · [SPI](../interface_digital_spi/example/example_0415/README.md) · [UART](../interface_digital_uart/example/example_0493/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0541/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0586/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0764/README.md) |

[Panel](#circuit-1) | [Resistor network](#circuit-2) | [Linear regulator](#circuit-3) | [Radio](#circuit-4) | [Strap](#circuit-5) | [Antenna](#circuit-6) | [Antenna feed header](#circuit-7) | [GPIO header](#circuit-8) | [Power header](#circuit-9) | [SPI header](#circuit-10) | [GPIO header](#circuit-11) | [Switch](#circuit-12) | [3.3V rail bypass](#circuit-13) | [Reset](#circuit-14)

<a name="circuit-1"></a>
### Panel · LCD1 · OLED 128x32

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · LCD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0017](../functional_block_display_panel_oled/example/example_0017/README.md) | LCD1 OLED 128x32 (unmatched) · [R3 390K](https://oom.lt/electronic_resistor_0603_390000_ohm) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Resistor network · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0290](../functional_block_configuration_resistor_network/example/example_0290/README.md) | [R5 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0064](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0064/README.md)<br>↳ Input bypass · C2 10uF · 5.0V to GND<br>↳ Output bypass · C3 10uF · 3.3V to GND | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Radio · U4 · RFM69/9x

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Radio · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [example_0008](../functional_block_communication_radio/example/example_0008/README.md) | U4 RFM69/9x (unmatched) |

<a name="circuit-5"></a>
### Strap · 8 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · CS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0377](../functional_block_configuration_strap/example/example_0377/README.md) | CS0 SOLDERJUMPERCLOSED (unmatched) |
| [B6 · Strap · DIO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0381](../functional_block_configuration_strap/example/example_0381/README.md) | DIO0 SOLDERJUMPERCLOSED (unmatched) |
| [B7 · Strap · DIO1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0382](../functional_block_configuration_strap/example/example_0382/README.md) | DIO1 SOLDERJUMPERCLOSED (unmatched) |
| [B8 · Strap · DIO2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0383](../functional_block_configuration_strap/example/example_0383/README.md) | DIO2 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap · MISO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0384](../functional_block_configuration_strap/example/example_0384/README.md) | MISO0 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Strap · MOSI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0378](../functional_block_configuration_strap/example/example_0378/README.md) | MOSI0 SOLDERJUMPERCLOSED (unmatched) |
| [B11 · Strap · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0379](../functional_block_configuration_strap/example/example_0379/README.md) | RST0 SOLDERJUMPERCLOSED (unmatched) |
| [B12 · Strap · SCK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0380](../functional_block_configuration_strap/example/example_0380/README.md) | SCK0 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-6"></a>
### Antenna · X1 · uFL/SMA

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Antenna · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [example_0012](../functional_block_connector_antenna/example/example_0012/README.md) | X1 uFL/SMA (unmatched) |

<a name="circuit-7"></a>
### Antenna feed header · JP6 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Antenna feed header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1199](../functional_block_connector_header/example/example_1199/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP6 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### GPIO header · 25 pads · 2.54 mm · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · GPIO header · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1200](../functional_block_connector_header/example/example_1200/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B18 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1203](../functional_block_connector_header/example/example_1203/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-9"></a>
### Power header · JP2 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1201](../functional_block_connector_header/example/example_1201/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-10"></a>
### SPI header · JP1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1202](../functional_block_connector_header/example/example_1202/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-11"></a>
### GPIO header · RPI1 · 82 pads

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0021](../functional_block_connector_host_raspberry_pi/example/example_0021/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |

<a name="circuit-12"></a>
### Switch · 3 × 6mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0394](../functional_block_input_switch/example/example_0394/README.md) | [SW1 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B21 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0395](../functional_block_input_switch/example/example_0395/README.md) | [SW2 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |
| [B22 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0396](../functional_block_input_switch/example/example_0396/README.md) | [SW3 6mm](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |

<a name="circuit-13"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B24 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-14"></a>
### Reset · IC5 · APX803

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0088](../functional_block_programming_reset/example/example_0088/README.md) | IC5 APX803 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 is marked RFM69/9x. Check the fitted module and SPI links. The OLED uses I²C and U1 supplies local 3.3V. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 216 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Antenna feed | ANT reaches U4 and X1. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B15) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Host rails | 5.0V, RPI_3.3V and ground. Keep RPI_3.3V distinct from the local regulator output. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Radio SPI | RFM_SCK, MOSI, MISO, select and reset reach U4 on the module side of the links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Radio DIO | DIO0 through DIO4 reach U4. DIO0–2 have Pi links. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi radio and OLED buses | Radio SPI and OLED SCL and SDA share the Pi rows. Check the fitted radio and links. |
<!-- catalogue-blocks:end -->
