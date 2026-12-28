# Hardware/Qwiic RFID - IDXXLA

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

OOMP matched **19 of 23 eligible references (82.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J5, J6, J7 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LS1 | BUZZER-SMD | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | ATTINY84-ARDUINO | SO14 | No supported OOMP component family could be inferred. |
| U2 | ID-12/20SMD | ID-12_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_RFID_ID-XXLA)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [rfid_reader](../../navigation/board_pattern/rfid_reader/README.md) / [i2c](../../navigation/board_pattern/rfid_reader/i2c/README.md) / [example_0001](../board_pattern_rfid_reader_i2c/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic RFID IDXXLA modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0695/README.md) · [SPI](../interface_digital_spi/example/example_0304/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0171/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0324/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0562/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0627/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0633/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0247/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Low side transistor](#circuit-1) | [Output pullup](#circuit-2) | [Qwiic · I²C](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Microcontroller](#circuit-6) | [Rfid](#circuit-7) | [Address](#circuit-8) | [RFID antenna 1 header](#circuit-9) | [Data only header](#circuit-10) | [Isp](#circuit-11) | [Reset bias](#circuit-12)

<a name="circuit-1"></a>
### Low side transistor · Q1 · 600mA/40V

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Low side transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [example_0009](../functional_block_drive_low_side_transistor/example/example_0009/README.md) | Q1 600mA/40V (unmatched) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · LS1 BUZZER-SMD (unmatched) · JP9 BUZZ (unmatched) |

<a name="circuit-2"></a>
### Output pullup · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Output pullup · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0010](../functional_block_configuration_output_pullup/example/example_0010/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · JP8 INT (unmatched) |

<a name="circuit-3"></a>
### Qwiic · I²C · J2 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Qwiic · I²C · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0141](../functional_block_connector_i2c_qwiic/example/example_0141/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R4 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0266](../functional_block_communication_i2c_pullups/example/example_0266/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0300](../functional_block_indicator_status_power/example/example_0300/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Microcontroller · U1 · ATTINY84-ARDUINO

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [example_0007](../functional_block_controller_microcontroller_attiny84/example/example_0007/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.92 mm) | U1 ATTINY84-ARDUINO (unmatched) |
| [B13 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Rfid · U2 · ID-12/20SMD

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rfid · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [example_0002](../functional_block_communication_rfid/example/example_0002/README.md) | U2 ID-12/20SMD (unmatched) |

<a name="circuit-8"></a>
### Address · JP7 · ADR

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0226](../functional_block_configuration_address/example/example_0226/README.md) | JP7 ADR (unmatched) |

<a name="circuit-9"></a>
### RFID antenna 1 header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B9 · RFID antenna 1 header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2487](../functional_block_connector_header/example/example_2487/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J1 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · RFID antenna 2 header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2488](../functional_block_connector_header/example/example_2488/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J6 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-10"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2484](../functional_block_connector_header/example/example_2484/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Data only header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1803](../functional_block_connector_header/example/example_1803/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J7 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### Isp · J8 · AVR_SPI_PROG_3X2TESTPOINTS

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Isp · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0025](../functional_block_programming_isp/example/example_0025/README.md) | J8 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

<a name="circuit-12"></a>
### Reset bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Reset bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0095](../functional_block_programming_reset_bias/example/example_0095/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J6 expose the antenna pair. J8 adds MISO and reset to the shared I2C lines. J5 takes INT and J7 takes reset. DATA_UART and TAG_IN_RANGE run between reader and MCU.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | I2C and supply | SCL/SCK and SDA/MOSI share programming pins. J8 adds MISO and reset. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B9) | RFID antenna 1 | ANT1 reaches the corresponding U2 reader contact. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B10) | Control and status | Use the control or status pins · Exposes ~{INT} · connects to U1 ATTINY84-ARDUINO |
| [J6](oomp_normalized/presentation/functional_blocks.html#B11) | RFID antenna 2 | ANT2 reaches the corresponding U2 reader contact. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Control and status | Use the control or status pins · Exposes ~{RST} · connects to J8 AVR_SPI_PROG_3X2TESTPOINTS / R2 10k |
<!-- catalogue-blocks:end -->
