# Adafruit Motor HAT rev A

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **19 of 27 eligible references (70.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 44 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C10 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| MPOWER0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6, R8, R9 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 47uF/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| C5 | 47uF+/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| IC1 | TB6612FNG | SSOP24 | No supported OOMP component family could be inferred. |
| IC3 | TB6612FNG | SSOP24 | No supported OOMP component family could be inferred. |
| Q1 | AOD417 | D-PAK_TO252AA | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | PI_HAT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | PCA9685 | TSSOP28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **224 DRC violations** (21 errors and 203 warnings) and **21 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-DC-Stepper-Motor-HAT-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [i2c](../../navigation/board_pattern/driver/i2c/README.md) / [adafruit](../../navigation/board_pattern/driver/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Motor HAT modules">](oomp_normalized/presentation/module_square.svg)

[Memory](#memory-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · CAT24C32 ID](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [adafruit](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/adaf_09231e/README.md) | U1 CAT24C32 (unmatched) · [R1 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R2 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R3 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PCA9685 drive](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [pwm](../../navigation/functional_block/controller/pwm/README.md) / [pca9685](../../navigation/functional_block/controller/pwm/pca9685/README.md) / [adafruit](../../navigation/functional_block/controller/pwm/pca9685/adafruit/README.md) / [adaf_2cb754](../../navigation/functional_block/controller/pwm/pca9685/adafruit/adaf_2cb754/README.md) | U2 PCA9685 (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R8 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · A3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · TB6612FNG 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [adafruit](../../navigation/functional_block/drive/motor/tb6612/adafruit/README.md) / [adaf_2cb754](../../navigation/functional_block/drive/motor/tb6612/adafruit/adaf_2cb754/README.md) | IC1 TB6612FNG (unmatched) · [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · C5 47uF+/16v (unmatched) |
| [B4 · TB6612FNG 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [adafruit](../../navigation/functional_block/drive/motor/tb6612/adafruit/README.md) / [adaf_2cb754_b4](../../navigation/functional_block/drive/motor/tb6612/adafruit/adaf_2cb754_b4/README.md) | IC3 TB6612FNG (unmatched) · C4 47uF/16v (unmatched) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_d6f34a](../../navigation/functional_block/indicator/status/power/adafruit/adaf_d6f34a/README.md) | [LED1 Green](https://oom.lt/electronic_led_0805_green) · [R7 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pi signal access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b15](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b15/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B7 · Spare PWM outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_1af156_b21](../../navigation/functional_block/connector/header/adafruit/adaf_1af156_b21/README.md) | [JP1 HEADER-1X476MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_1273b3](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_1273b3/README.md) | RPI1 RASPBERRYPI_BPLUS_HATSLOTS (unmatched) |
| [B9 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_2cb754](../../navigation/functional_block/connector/terminal/adafruit/adaf_2cb754/README.md) | [MPOWER0 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_2cb754_b10](../../navigation/functional_block/connector/terminal/adafruit/adaf_2cb754_b10/README.md) | [J1 1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B11 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_2cb754_b11](../../navigation/functional_block/connector/terminal/adafruit/adaf_2cb754_b11/README.md) | [J3 1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B14 · Reverse polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [reverse_polarity](../../navigation/functional_block/power_supply/reverse_polarity/README.md) / [adafruit](../../navigation/functional_block/power_supply/reverse_polarity/adafruit/README.md) / [adaf_2cb754](../../navigation/functional_block/power_supply/reverse_polarity/adafruit/adaf_2cb754/README.md) | Q1 AOD417 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_46993b_b36](../../navigation/functional_block/test/contact/adafruit/adaf_46993b_b36/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_46993b_b35](../../navigation/functional_block/test/contact/adafruit/adaf_46993b_b35/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_46993b_b34](../../navigation/functional_block/test/contact/adafruit/adaf_46993b_b34/README.md) | TP3 TESTPOINTROUND2MM (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_46993b_b33](../../navigation/functional_block/test/contact/adafruit/adaf_46993b_b33/README.md) | TP4 TESTPOINTROUND2MM (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2cb754&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_46993b](../../navigation/functional_block/test/contact/adafruit/adaf_46993b/README.md) | TP5 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two TB6612FNG bridges take PWM2-7 and PWM8-13 from U2. Address A5 ties high. A0-4 have separate bias and straps. CAT24C32 has a separate Pi identification bus.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 217 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi signal access | Connect to RPI1 SCL/SDA, RXD/TXD, MOSI, MISO, SCLK, both chip selects and 16 GPIO. SCL/SDA also drive U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Spare PWM outputs | Connect to U2 PWM0, PWM1, PWM14 and PWM15 outside the two motor banks. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B8) | Raspberry Pi host | EECLK and EEDATA reach U1. SCL/SDA drive U2. SPI, UART and GPIO pass to CONN1 with host power on RPI1. |
<!-- catalogue-blocks:end -->
