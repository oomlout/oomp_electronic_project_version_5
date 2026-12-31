# Adafruit Servo HAT rev A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 25 eligible references (44.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 44 footprints. The last render placed 7 component models. Check model coverage for R11, R4, UNK5VIN0, R5, RPI1, X1, LED1, C2, R13, Q1, U2, R12, JP5, JP6, JP2, R14, JP1, U1, TP5, TP2, TP6, TP4, TP3, TP1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q1 | 1 | [`electronic_transistor_to_252_2_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aod417`](https://oom.lt/electronic_transistor_to_252_2_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aod417) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_memory_serial_eeprom_32_kilobit_soic_8_onsemi_cat24c32wi_gt3`](https://oom.lt/electronic_ic_memory_serial_eeprom_32_kilobit_soic_8_onsemi_cat24c32wi_gt3) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U2 | 1 | [`electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118`](https://oom.lt/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | — | E3,5-8 | Component family was inferred, but package size was not. |
| JP1 | — | 3X04 | No supported OOMP component family could be inferred. |
| JP2 | — | 3X04 | No supported OOMP component family could be inferred. |
| JP5 | — | 3X04 | No supported OOMP component family could be inferred. |
| JP6 | — | 3X04 | No supported OOMP component family could be inferred. |
| R4 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R5 | 10K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R11 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R12 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R13 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R14 | 220 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | PI_HAT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [servo](../../navigation/board_pattern/drive/servo/README.md) / [example_0003](../board_pattern_drive_servo/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Servo HAT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0238/README.md) · [SPI](../interface_digital_spi/example/example_0092/README.md) · [UART](../interface_digital_uart/example/example_0117/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi HAT](../form_factor_raspberry_pi_hat/example/example_0005/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0009/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0176/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0205/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0209/README.md) |

[Eeprom](#circuit-1) | [Pwm](#circuit-2) | [Resistor network](#circuit-3) | [Indicator](#circuit-4) | [Barrel](#circuit-5) | [GPIO header](#circuit-6) | [Servo PWM 4-7 header](#circuit-7) | [GPIO header](#circuit-8) | [Terminal](#circuit-9) | [+5V rail bypass](#circuit-10) | [Reverse polarity](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Eeprom · U1 · CAT24C32

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [example_0001](../functional_block_memory_eeprom_cat24c32/example/example_0001/README.md) | [U1 CAT24C32](https://oom.lt/electronic_ic_memory_serial_eeprom_32_kilobit_soic_8_onsemi_cat24c32wi_gt3) · [R1 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R2 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R3 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

<a name="circuit-2"></a>
### Pwm · U2 · PCA9685

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pwm · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [pwm](../../navigation/functional_block/controller/pwm/README.md) / [pca9685](../../navigation/functional_block/controller/pwm/pca9685/README.md) / [example_0004](../functional_block_controller_pwm_pca9685/example/example_0004/README.md)<br>↳ Local bypass · C1 10uF · 3.3V to GND | [U2 PCA9685](https://oom.lt/electronic_ic_driver_led_pwm_16_channel_tssop_28_nxp_pca9685pw_118) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · R4 10K (unmatched) · R5 10K (unmatched) · SJ_A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · SJ_A5 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Resistor network · 4 × 220

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor network · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0240](../functional_block_configuration_resistor_network/example/example_0240/README.md) | R11 220 (unmatched) |
| [B4 · Resistor network · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0071](../functional_block_configuration_resistor_network/example/example_0071/README.md) | R12 220 (unmatched) |
| [B5 · Resistor network · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0241](../functional_block_configuration_resistor_network/example/example_0241/README.md) | R13 220 (unmatched) |
| [B6 · Resistor network · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0072](../functional_block_configuration_resistor_network/example/example_0072/README.md) | R14 220 (unmatched) |

<a name="circuit-4"></a>
### Indicator · LED1 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0025](../functional_block_indicator_status_power/example/example_0025/README.md) | [LED1 GREEN](https://oom.lt/electronic_led_0805_green) · [R10 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-5"></a>
### Barrel · X1 · 2.1mm SMT

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Barrel · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [example_0002](../functional_block_connector_barrel/example/example_0002/README.md) | X1 2.1mm SMT (unmatched) |

<a name="circuit-6"></a>
### GPIO header · CONN1 · 25 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO header · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1200](../functional_block_connector_header/example/example_1200/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |

<a name="circuit-7"></a>
### Servo PWM 4-7 header · 4 × 3 × 4 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Servo PWM 4-7 header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0315](../functional_block_connector_header/example/example_0315/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [triple_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/triple_row/README.md) | JP1 HEADER-3X04 (unmatched) |
| [B11 · Servo PWM 0-3 header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0316](../functional_block_connector_header/example/example_0316/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [triple_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/triple_row/README.md) | JP2 HEADER-3X04 (unmatched) |
| [B12 · Servo PWM 12-15 header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0317](../functional_block_connector_header/example/example_0317/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [triple_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/triple_row/README.md) | JP5 HEADER-3X04 (unmatched) |
| [B13 · Servo PWM 8-11 header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0318](../functional_block_connector_header/example/example_0318/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [triple_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/triple_row/README.md) | JP6 HEADER-3X04 (unmatched) |

<a name="circuit-8"></a>
### GPIO header · RPI1 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0003](../functional_block_connector_host_raspberry_pi/example/example_0003/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 RASPBERRYPI_BPLUS_HATSLOTS (unmatched) |

<a name="circuit-9"></a>
### Terminal · UNK5VIN0 · 3.5mm term

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Terminal · UNK5VIN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0035](../functional_block_connector_terminal/example/example_0035/README.md) | UNK5VIN0 3.5mm term (unmatched) |

<a name="circuit-10"></a>
### +5V rail bypass · C2 · CPOL-USE3.5-8

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0281](../functional_block_power_supply_bypass/example/example_0281/README.md) | C2 CPOL-USE3.5-8 (unmatched) |

<a name="circuit-11"></a>
### Reverse polarity · Q1 · AOD417

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reverse polarity · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [reverse_polarity](../../navigation/functional_block/power_supply/reverse_polarity/README.md) / [example_0003](../functional_block_power_supply_reverse_polarity/example/example_0003/README.md) | [Q1 AOD417](https://oom.lt/electronic_transistor_to_252_2_mosfet_p_channel_enhancement_mode_30_volt_alpha_and_omega_semiconductor_aod417) |

<a name="circuit-12"></a>
### Test contacts · 6 × TPB1,27

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0093](../functional_block_test_contact/example/example_0093/README.md) | TP1 TPB1,27 (unmatched) |
| [B19 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0094](../functional_block_test_contact/example/example_0094/README.md) | TP2 TPB1,27 (unmatched) |
| [B20 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0095](../functional_block_test_contact/example/example_0095/README.md) | TP3 TPB1,27 (unmatched) |
| [B21 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0096](../functional_block_test_contact/example/example_0096/README.md) | TP4 TPB1,27 (unmatched) |
| [B22 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0097](../functional_block_test_contact/example/example_0097/README.md) | TP5 TPB1,27 (unmatched) |
| [B23 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382da2&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0098](../functional_block_test_contact/example/example_0098/README.md) | TP6 TPB1,27 (unmatched) |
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
