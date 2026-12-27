# LIS3DH-breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_jedp_lis3_dh_breakout_lis3dh_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_jedp_lis3_dh_breakout_lis3dh_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 13 eligible references (92.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 16 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LIS3DH | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | no footprint |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10µ | Capacitor_SMD:CP_Elec_4x4.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **50 DRC violations** (9 errors and 41 warnings) and **0 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jedp/LIS3DH-breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_jedp_lis3_dh_breakout_lis3dh_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [jedp](../../navigation/board_pattern/sensor_breakout/i2c/jedp/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Jed Parsons LIS3DH modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Sensor](#sensor-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Headers](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [dual_six_pin](../../navigation/functional_block/connector/header/dual_six_pin/README.md) / [jedp](../../navigation/functional_block/connector/header/dual_six_pin/jedp/README.md) / [jedp_3530cc](../../navigation/functional_block/connector/header/dual_six_pin/jedp/jedp_3530cc/README.md) | [J1 Conn_01x06_Female](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · [J2 Conn_01x06_Female](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LIS3DH](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [accelerometer](../../navigation/functional_block/sensor/motion/accelerometer/README.md) / [lis3dh](../../navigation/functional_block/sensor/motion/accelerometer/lis3dh/README.md) / [jedp](../../navigation/functional_block/sensor/motion/accelerometer/lis3dh/jedp/README.md) / [jedp_3530cc](../../navigation/functional_block/sensor/motion/accelerometer/lis3dh/jedp/jedp_3530cc/README.md) | [LIS3DH LIS3DH](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) · [C2 0.1µ](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1µ](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C1 10µ (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · CS and address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [cs_address](../../navigation/functional_block/communication/handshake/cs_address/README.md) / [jedp](../../navigation/functional_block/communication/handshake/cs_address/jedp/README.md) / [jedp_3530cc](../../navigation/functional_block/communication/handshake/cs_address/jedp/jedp_3530cc/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · I2C_ADDR I2C ADDR (unmatched) |
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [jedp](../../navigation/functional_block/communication/i2c/pullups/jedp/README.md) / [jedp_3530cc](../../navigation/functional_block/communication/i2c/pullups/jedp/jedp_3530cc/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · I2C_EN I2C EN (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power light](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [jedp](../../navigation/functional_block/indicator/status/power/jedp/README.md) / [jedp_3530cc](../../navigation/functional_block/indicator/status/power/jedp/jedp_3530cc/README.md) | [D1 LED PWR](https://oom.lt/electronic_led_0603) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I/O rail link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3530cc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [jedp](../../navigation/functional_block/power_supply/rail_selector/jedp/README.md) / [jedp_3530cc](../../navigation/functional_block/power_supply/rail_selector/jedp/jedp_3530cc/README.md) | VDD_IO_3V3 VCC_IO = VCC (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 carries the shared I2C and SPI pins. J2 exposes both supply rails and three ADC contacts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 53 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify JP1 to JP3 bridge states and I/O supply before use. The pull-ups take +3V3. C1 is unmatched.
<!-- catalogue-blocks:end -->
