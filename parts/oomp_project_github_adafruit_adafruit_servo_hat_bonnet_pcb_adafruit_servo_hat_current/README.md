# Adafruit Servo HAT rev A

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 31 eligible references (25.8%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 44 footprints. The last render placed 7 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | — | E3,5-8 | Component family was inferred, but package size was not. |
| JP1 | — | 3X04 | No supported OOMP component family could be inferred. |
| JP2 | — | 3X04 | No supported OOMP component family could be inferred. |
| JP5 | — | 3X04 | No supported OOMP component family could be inferred. |
| JP6 | — | 3X04 | No supported OOMP component family could be inferred. |
| Q1 | AOD417 | TO252 | Component family was inferred, but package size was not. |
| R4 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R5 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R11 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R12 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R13 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R14 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | PI_HAT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| TP1 | TPB1,27 | B1,27 | No supported OOMP component family could be inferred. |
| TP2 | TPB1,27 | B1,27 | No supported OOMP component family could be inferred. |
| TP3 | TPB1,27 | B1,27 | No supported OOMP component family could be inferred. |
| TP4 | TPB1,27 | B1,27 | No supported OOMP component family could be inferred. |
| TP5 | TPB1,27 | B1,27 | No supported OOMP component family could be inferred. |
| TP6 | TPB1,27 | B1,27 | No supported OOMP component family could be inferred. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | PCA9685 | TSSOP28 | No supported OOMP component family could be inferred. |
| UNK5VIN0 | 3.5mm term | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X1 | 2.1mm SMT | DCJACK_2MM_SMT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **201 DRC violations** (19 errors and 182 warnings) and **23 unconnected items**. 24 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Servo-HAT-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [i2c](../../navigation/board_pattern/driver/i2c/README.md) / [adafruit](../../navigation/board_pattern/driver/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Servo HAT modules">](oomp_normalized/presentation/module_square.svg)

[Memory](#memory-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · CAT24C32 ID](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [adafruit](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/adaf_09231e/README.md) | U1 CAT24C32 (unmatched) · [R1 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R2 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R3 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PCA9685 servo PWM](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [pwm](../../navigation/functional_block/controller/pwm/README.md) / [pca9685](../../navigation/functional_block/controller/pwm/pca9685/README.md) / [adafruit](../../navigation/functional_block/controller/pwm/pca9685/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/controller/pwm/pca9685/adafruit/adaf_382da2/README.md) | U2 PCA9685 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · R4 10K (unmatched) · R5 10K (unmatched) · SJ_A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A5 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_bdef94_b2](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_bdef94_b2/README.md) | R11 220 (unmatched) |
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_382da2/README.md) | R12 220 (unmatched) |
| [B5 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_bdef94_b3](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_bdef94_b3/README.md) | R13 220 (unmatched) |
| [B6 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_382da2_b6](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_382da2_b6/README.md) | R14 220 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/indicator/status/power/adafruit/adaf_382da2/README.md) | [LED1 GREEN](https://oom.lt/electronic_led_0805_green) · [R10 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [adafruit](../../navigation/functional_block/connector/barrel/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/connector/barrel/adafruit/adaf_382da2/README.md) | X1 2.1mm SMT (unmatched) |
| [B9 · Pi signal access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b15](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b15/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B10 · Servo PWM 4-7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/connector/header/adafruit/adaf_382da2/README.md) | JP1 HEADER-3X04 (unmatched) |
| [B11 · Servo PWM 0-3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_382da2_b11](../../navigation/functional_block/connector/header/adafruit/adaf_382da2_b11/README.md) | JP2 HEADER-3X04 (unmatched) |
| [B12 · Servo PWM 12-15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_382da2_b12](../../navigation/functional_block/connector/header/adafruit/adaf_382da2_b12/README.md) | JP5 HEADER-3X04 (unmatched) |
| [B13 · Servo PWM 8-11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_382da2_b13](../../navigation/functional_block/connector/header/adafruit/adaf_382da2_b13/README.md) | JP6 HEADER-3X04 (unmatched) |
| [B14 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_1273b3](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_1273b3/README.md) | RPI1 RASPBERRYPI_BPLUS_HATSLOTS (unmatched) |
| [B15 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/connector/terminal/adafruit/adaf_382da2/README.md) | UNK5VIN0 3.5mm term (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_382da2/README.md) | C2 CPOL-USE3.5-8 (unmatched) |
| [B17 · Reverse polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [reverse_polarity](../../navigation/functional_block/power_supply/reverse_polarity/README.md) / [adafruit](../../navigation/functional_block/power_supply/reverse_polarity/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/power_supply/reverse_polarity/adafruit/adaf_382da2/README.md) | Q1 AOD417 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_382da2](../../navigation/functional_block/test/contact/adafruit/adaf_382da2/README.md) | TP1 TPB1,27 (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_382da2_b19](../../navigation/functional_block/test/contact/adafruit/adaf_382da2_b19/README.md) | TP2 TPB1,27 (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_382da2_b20](../../navigation/functional_block/test/contact/adafruit/adaf_382da2_b20/README.md) | TP3 TPB1,27 (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_382da2_b21](../../navigation/functional_block/test/contact/adafruit/adaf_382da2_b21/README.md) | TP4 TPB1,27 (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_382da2_b22](../../navigation/functional_block/test/contact/adafruit/adaf_382da2_b22/README.md) | TP5 TPB1,27 (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_382da2_b23](../../navigation/functional_block/test/contact/adafruit/adaf_382da2_b23/README.md) | TP6 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RPI1 has 40 lands. U1 sits on EECLK/EEDATA. R7 pulls OE down. R11-14 carry four independent PWM series paths each. Q1 feeds the separate +5V servo rail.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 241 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B9) | Pi signal access | Connect to RPI1 SCL/SDA, RXD/TXD, MOSI, MISO, SCLK, both chip selects and 16 GPIO. SCL/SDA also drive U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Servo PWM 4-7 | U2 PWM4 to PWM7 via R11 with +5V and ground for each servo. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Servo PWM 0-3 | U2 PWM0 to PWM3 via R13 with +5V and ground for each servo. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | Servo PWM 12-15 | U2 PWM12 to PWM15 via R12 with +5V and ground for each servo. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | Servo PWM 8-11 | U2 PWM8 to PWM11 via R14 with +5V and ground for each servo. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B14) | Raspberry Pi host | EECLK and EEDATA reach U1. SCL/SDA drive U2. SPI, UART and GPIO pass to CONN1 with host power on RPI1. |
<!-- catalogue-blocks:end -->
