# Adafruit Triple LED Matrix Bonnet

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 11 eligible references (18.2%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 99 other references. The PCB contains 88 footprints. The last render placed 2 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| M1 | 2x8 IDC | 2X08_SHROUDED | No supported OOMP component family could be inferred. |
| M2 | 2x8 IDC | 2X08_SHROUDED | No supported OOMP component family could be inferred. |
| M3 | 2x8 IDC | 2X08_SHROUDED | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_2X20_THMSMT | RASPI_2X20_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SPDT | EG1390 | No supported OOMP component family could be inferred. |
| U1 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U2 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U3 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U5 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **138 DRC violations** (38 errors and 100 warnings) and **41 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Triple-LED-Matrix-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_triple_led_matrix_bonnet_pcb_adafruit_triple_led_matrix_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [matrix](../../navigation/board_pattern/display_shield/matrix/README.md) / [adafruit](../../navigation/board_pattern/display_shield/matrix/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Triple LED Matrix Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Input](#input-blocks) | [Logic](#logic-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_db9d54/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B2 · RGB matrix](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dbeb55](../../navigation/functional_block/connector/header/adafruit/adaf_dbeb55/README.md) | M1 2x8 IDC (unmatched) |
| [B3 · RGB matrix](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dbeb55_b3](../../navigation/functional_block/connector/header/adafruit/adaf_dbeb55_b3/README.md) | M2 2x8 IDC (unmatched) |
| [B4 · RGB matrix](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dbeb55_b4](../../navigation/functional_block/connector/header/adafruit/adaf_dbeb55_b4/README.md) | M3 2x8 IDC (unmatched) |
| [B5 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dbeb55_b5](../../navigation/functional_block/connector/header/adafruit/adaf_dbeb55_b5/README.md) | [JP1 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B6 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_dbeb55](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_dbeb55/README.md) | RPI1 RASPBERRYPI_BPLUS_2X20_THMSMT (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dbeb55](../../navigation/functional_block/input/switch/adafruit/adaf_dbeb55/README.md) | SW1 SPDT (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_dbeb55](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_dbeb55/README.md) | U1 74AHCT245 (unmatched) |
| [B9 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_dbeb55_b9](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_dbeb55_b9/README.md) | U2 74AHCT245 (unmatched) |
| [B10 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_dbeb55_b10](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_dbeb55_b10/README.md) | U3 74AHCT245 (unmatched) |
| [B11 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbeb55&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_dbeb55_b11](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_dbeb55_b11/README.md) | U5 74AHCT245 (unmatched) |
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
