# Adafruit Triple LED Matrix Bonnet

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 11 eligible references (54.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 99 other references. The PCB contains 88 footprints. The last render placed 2 component models. Check model coverage for M1, RPI1, SW1, M2, M3, U1, U2, U5, U3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1, U2, U3, U5 | 4 | [`electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118`](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| M1 | 2x8 IDC | 2X08_SHROUDED | No supported OOMP component family could be inferred. |
| M2 | 2x8 IDC | 2X08_SHROUDED | No supported OOMP component family could be inferred. |
| M3 | 2x8 IDC | 2X08_SHROUDED | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_2X20_THMSMT | RASPI_2X20_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SPDT | EG1390 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **138 DRC violations** (38 errors and 100 warnings) and **41 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Triple-LED-Matrix-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [led_matrix](../../navigation/board_pattern/display/led_matrix/README.md) / [example_0010](../board_pattern_display_led_matrix/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Triple LED Matrix Bonnet modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0873/README.md) · [SPI](../interface_digital_spi/example/example_0382/README.md) · [UART](../interface_digital_uart/example/example_0454/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0018/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0220/README.md) |

[I²C · JST SH](#circuit-1) | [Data only header](#circuit-2) | [Power header](#circuit-3) | [GPIO header](#circuit-4) | [Switch](#circuit-5) | [Bus transceiver](#circuit-6)

<a name="circuit-1"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0179](../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-2"></a>
### Data only header · 3 × 2 × 8 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Data only header · M1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1106](../functional_block_connector_header/example/example_1106/README.md)<br>M1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | M1 2x8 IDC (unmatched) |
| [B3 · Data only header · M2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1107](../functional_block_connector_header/example/example_1107/README.md)<br>M2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | M2 2x8 IDC (unmatched) |
| [B4 · Data only header · M3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1108](../functional_block_connector_header/example/example_1108/README.md)<br>M3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | M3 2x8 IDC (unmatched) |

<a name="circuit-3"></a>
### Power header · JP1 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1109](../functional_block_connector_header/example/example_1109/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-4"></a>
### GPIO header · RPI1 · 80 pads

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0019](../functional_block_connector_host_raspberry_pi/example/example_0019/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 RASPBERRYPI_BPLUS_2X20_THMSMT (unmatched) |

<a name="circuit-5"></a>
### Switch · SW1 · SPDT

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0365](../functional_block_input_switch/example/example_0365/README.md) | SW1 SPDT (unmatched) |

<a name="circuit-6"></a>
### Bus transceiver · 4 × 74AHCT245

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bus transceiver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0009](../functional_block_logic_bus_transceiver/example/example_0009/README.md) | [U1 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) |
| [B9 · Bus transceiver · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0012](../functional_block_logic_bus_transceiver/example/example_0012/README.md) | [U2 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) |
| [B10 · Bus transceiver · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0010](../functional_block_logic_bus_transceiver/example/example_0010/README.md) | [U3 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) |
| [B11 · Bus transceiver · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [example_0011](../functional_block_logic_bus_transceiver/example/example_0011/README.md) | [U5 74AHCT245](https://oom.lt/electronic_ic_logic_octal_bus_transceiver_tri_state_tssop_20_nexperia_74ahct245pw_118) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Verify 74AHCT245 vs 74LCX245. SW1 selects ADDR_E routing. U2 uses SCL and SDA as matrix signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 223 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B2) | RGB matrix | Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E. |
| [M2](oomp_normalized/presentation/functional_blocks.html#B3) | RGB matrix | Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E. |
| [M3](oomp_normalized/presentation/functional_blocks.html#B4) | RGB matrix | Buffered RGB, CLK, LAT and address lines reach each matrix. Check SW1 for row E. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Power rails | Shared contacts on +5V, 3.3V, GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi matrix display I/O | Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground. |
<!-- catalogue-blocks:end -->
