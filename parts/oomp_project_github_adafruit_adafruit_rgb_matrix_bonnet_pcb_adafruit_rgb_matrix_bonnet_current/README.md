# Adafruit RGB Matrix Bonnet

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

OOMP matched **7 of 15 eligible references (46.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R13 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3, U5 | 2 | [`electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118`](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC3 | MAX4866T | SOT23-6 | No supported OOMP component family could be inferred. |
| JP15 | HEADER-2X8_SHROUDED | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| MATRIX_PWR0 | PINHEAD | TERMBLOCK508 | No supported OOMP component family could be inferred. |
| Q1 | AON3414 | POWERPAK-1212-8 | Component family was inferred, but package size was not. |
| Q2 | AON7401 | POWERDI3333 | Numbered PCB contacts differ from catalogue pins. Check tabs and exposed pads. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| X1 | 2.1mm DC | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-Matrix-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_bonnet_pcb_adafruit_rgb_matrix_bonnet_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [led_matrix](../../navigation/board_pattern/display/led_matrix/README.md) / [example_0009](../board_pattern_display_led_matrix/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit RGB Matrix Bonnet modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0832/README.md) · [SPI](../interface_digital_spi/example/example_0366/README.md) · [UART](../interface_digital_uart/example/example_0428/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0017/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0671/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0749/README.md) |

[Power input](#circuit-1) | [Indicator](#circuit-2) | [Diode](#circuit-3) | [Strap](#circuit-4) | [Contact](#circuit-5) | [GPIO header](#circuit-6) | [Power header](#circuit-7) | [Data only header](#circuit-8) | [GPIO header](#circuit-9) | [Power](#circuit-10) | [Bus transceiver](#circuit-11)

<a name="circuit-1"></a>
### Power input · IC3 · MAX4866T

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power input · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [power_input](../../navigation/functional_block/protection/power_input/README.md) / [example_0002](../functional_block_protection_power_input/example/example_0002/README.md) | IC3 MAX4866T (unmatched) · Q1 AON3414 (unmatched) · [Q2 AON7401](https://oom.lt/electronic_transistor_dfn_3_mm_x_3_mm_8_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aon7401) (candidate) · [R13 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Indicator · D2 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0118](../functional_block_indicator_status_power/example/example_0118/README.md) | [D2 green](https://oom.lt/electronic_led_0805_green) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Diode · D1 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0266](../functional_block_analog_diode/example/example_0266/README.md) | D1 MBR120 (unmatched) |

<a name="circuit-4"></a>
### Strap · SJ1 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0335](../functional_block_configuration_strap/example/example_0335/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-5"></a>
### Contact · X1 · 2.1mm DC

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0069](../functional_block_connector_contact/example/example_0069/README.md) | X1 2.1mm DC (unmatched) |

<a name="circuit-6"></a>
### GPIO header · CONN1 · 25 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1200](../functional_block_connector_header/example/example_1200/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |

<a name="circuit-7"></a>
### Power header · JP1 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1109](../functional_block_connector_header/example/example_1109/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-8"></a>
### Data only header · JP15 · 2 × 8 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1051](../functional_block_connector_header/example/example_1051/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP15 HEADER-2X8_SHROUDED (unmatched) |

<a name="circuit-9"></a>
### GPIO header · RPI1 · 82 pads

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0017](../functional_block_connector_host_raspberry_pi/example/example_0017/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |

<a name="circuit-10"></a>
### Power · MATRIX_PWR0 · PINHEAD

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power · MATRIX_PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0012](../functional_block_connector_power/example/example_0012/README.md) | MATRIX_PWR0 PINHEAD (unmatched) |

<a name="circuit-11"></a>
### Bus transceiver · 2 × 74AHCT245

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bus transceiver · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0007](../functional_block_logic_bus_transceiver/example/example_0007/README.md) | [U3 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) |
| [B12 · Bus transceiver · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0008](../functional_block_logic_bus_transceiver/example/example_0008/README.md) | [U5 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check 74AHCT245 vs 74LCX245. IC3 drives Q1 and Q2. X1 pads align with slots. SJ1 selects address E.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 196 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Power rails | Shared contacts on +5V, 3.3V, GND. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B8) | RGB matrix | Data and address lines share CLK and LAT. Check the E selection link. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B9) | Pi matrix display I/O | Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground. |
<!-- catalogue-blocks:end -->
