# Adafruit ISM330DHCX + LIS3MDL FeatherWing

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 28 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN4 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP4, MAG_HDR0 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R7 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | LIS3MDL | LGA12_2X2MM | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U$35 | LSM6DSOX | LGA-14L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **126 DRC violations** (54 errors and 72 warnings) and **24 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ISM330DHCX-LIS3MDL-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_shield](../../navigation/board_pattern/sensor_shield/README.md) / [i2c](../../navigation/board_pattern/sensor_shield/i2c/README.md) / [adafruit](../../navigation/board_pattern/sensor_shield/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit ISM330 DHCX + LIS3 MDL Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Address selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/configuration/address/adafruit/adaf_7bcdbe/README.md) | SJ1 SOLDERJUMPER (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Address selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_7bcdbe_b2](../../navigation/functional_block/configuration/address/adafruit/adaf_7bcdbe_b2/README.md) | SJ2 SOLDERJUMPER (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_7bcdbe/README.md) | [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP2 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B10 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/connector/feather/adafruit/adaf_7bcdbe/README.md) | MS1 FEATHERWING (unmatched) |
| [B11 · Feather signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/connector/header/adafruit/adaf_7bcdbe/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B12 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7bcdbe_b12](../../navigation/functional_block/connector/header/adafruit/adaf_7bcdbe_b12/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B13 · Auxiliary interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7bcdbe_b13](../../navigation/functional_block/connector/header/adafruit/adaf_7bcdbe_b13/README.md) | [JP4 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B14 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7bcdbe_b14](../../navigation/functional_block/connector/header/adafruit/adaf_7bcdbe_b14/README.md) | [MAG_HDR0 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_7bcdbe/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · LIS3MDL](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis3mdl](../../navigation/functional_block/sensor/motion/lis3mdl/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/lis3mdl/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/sensor/motion/lis3mdl/adafruit/adaf_7bcdbe/README.md) | IC1 LIS3MDL (unmatched) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · LSM6DSOX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm6dsox](../../navigation/functional_block/sensor/motion/lsm6dsox/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/lsm6dsox/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/sensor/motion/lsm6dsox/adafruit/adaf_7bcdbe/README.md) | U$35 LSM6DSOX (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/analog/capacitor/adafruit/adaf_7bcdbe/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_7bcdbe/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_7bcdbe_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_7bcdbe_b9/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/input/switch/adafruit/adaf_7bcdbe/README.md) | SW1 KMR2 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7bcdbe](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7bcdbe/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ISM330DHCX legend conflicts with LSM6DSOX at U$35. Confirm fitted IMU. JP4 exposes auxiliary lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 128 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The PCB legend and title identify ISM330DHCX. U$35 is LSM6DSOX with no value override. Confirm the fitted IMU and pinout.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Feather bus row | SCL and SDA share the host row with GPIO, EN, USB and VBAT. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B10) | Feather sensor bus | SCL and SDA carry sensor traffic alongside the 3.3 V rail and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Feather signal row | SCK, MOSI, MISO, RX and TX share the host row with GPIO and reset. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Control contacts | AD_AG, CS_AG and INT1/2 reach U$35. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Auxiliary interface | SCX and SDX reach SCL_EX and SDA_EX. OCS_AUX and SDO_AUX share the row. Check mode. |
| [MAG_HDR0](oomp_normalized/presentation/functional_blocks.html#B14) | Control contacts | AD_M, CS_M, DRDY and INTM reach IC1. |
<!-- catalogue-blocks:end -->
