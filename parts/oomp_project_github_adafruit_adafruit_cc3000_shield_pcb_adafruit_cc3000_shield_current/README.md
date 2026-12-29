# Adafruit CC3000 shield REV-B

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

OOMP matched **22 of 29 eligible references (75.9%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_2_2_pico_farad`](https://oom.lt/electronic_capacitor_0402_2_2_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125`](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP4, JP5 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L2 | 1 | [`electronic_inductor_0402_2_2_nano_henry`](https://oom.lt/electronic_inductor_0402_2_2_nano_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, minimum met geometry. Representative family only. | awaiting render |
| U3 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$35 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | DNC_10pF | _0402 | The component value could not be normalized into an OOMP ID. |
| CN2 | microSD | MICROSD | Component family was inferred, but package size was not. |
| FB1 | Ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| U1 | CC3000MOD | CC3000MOD | No supported OOMP component family could be inferred. |
| U2 | LT1117-3v | SOT223-R | No supported OOMP component family could be inferred. |
| U$36 | ARDUINO_R3_ICSP | ARDUINOR3_ICSP | No supported OOMP component family could be inferred. |
| X1 | 2450AT18B100 | ANT_2500AT44M0400 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_CC3000_Shield_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cc3000_shield_pcb_adafruit_cc3000_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [example_0011](../board_pattern_radio/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit CC3000 shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0536/README.md) · [UART](../interface_digital_uart/example/example_0282/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0430/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0479/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0483/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0323/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0417/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Radio](#circuit-1) | [Indicator](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Radio](#circuit-6) | [Strap](#circuit-7) | [Arduino shield](#circuit-8) | [Contact](#circuit-9) | [SPI header](#circuit-10) | [UART header](#circuit-11) | [Host breakout header](#circuit-12) | [GPIO header](#circuit-13) | [U fl](#circuit-14) | [Switch](#circuit-15) | [74hc4050](#circuit-16) | [Buffer](#circuit-17) | [Removable](#circuit-18) | [3.3V rail bypass](#circuit-19) | [Ferrite](#circuit-20) | [Test contacts](#circuit-21)

<a name="circuit-1"></a>
### Radio · C1 · 2.2pF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Radio · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [matching](../../navigation/functional_block/communication/radio/matching/README.md) / [example_0004](../functional_block_communication_radio_matching/example/example_0004/README.md) | [C1 2.2pF](https://oom.lt/electronic_capacitor_0402_2_2_pico_farad) · [C2 10pF](https://oom.lt/electronic_capacitor_0402_10_pico_farad) · C3 DNC_10pF (unmatched) · L1 DNP (unmatched) · [L2 2.2nH](https://oom.lt/electronic_inductor_0402_2_2_nano_henry) |

<a name="circuit-2"></a>
### Indicator · LED1 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0063](../functional_block_indicator_status_power/example/example_0063/README.md) | [LED1 green](https://oom.lt/electronic_led_0805_green) · [R1 470 ohm](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U2 · LT1117-3v

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lt1117](../../navigation/functional_block/power_supply/linear_regulator/lt1117/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_lt1117/example/example_0003/README.md)<br>↳ Output bypass · C8 10µF · 3.3V to GND | U2 LT1117-3v (unmatched) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C6 · 10µF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0273](../functional_block_analog_capacitor/example/example_0273/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0321](../functional_block_analog_rail_bias/example/example_0321/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0360](../functional_block_analog_rail_bias/example/example_0360/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-6"></a>
### Radio · U1 · CC3000MOD

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [cc3000](../../navigation/functional_block/communication/radio/cc3000/README.md) / [example_0001](../functional_block_communication_radio_cc3000/example/example_0001/README.md) | U1 CC3000MOD (unmatched) |

<a name="circuit-7"></a>
### Strap · MISOHW · MOSIHW + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0186](../functional_block_configuration_strap/example/example_0186/README.md) | SJ3 MISOHW (unmatched) |
| [B9 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0189](../functional_block_configuration_strap/example/example_0189/README.md) | SJ2 MOSIHW (unmatched) |
| [B10 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0187](../functional_block_configuration_strap/example/example_0187/README.md) | SJ4 SCKHW (unmatched) |
| [B11 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0188](../functional_block_configuration_strap/example/example_0188/README.md) | SJ1 TESTMODE (unmatched) |

<a name="circuit-8"></a>
### Arduino shield · U$36 · 38 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Arduino shield · U$36](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0015](../functional_block_connector_arduino/example/example_0015/README.md)<br>U$36 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$36 ARDUINO_R3_ICSP (unmatched) |

<a name="circuit-9"></a>
### Contact · X1 · 2450AT18B100

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0049](../functional_block_connector_contact/example/example_0049/README.md) | X1 2450AT18B100 (unmatched) |

<a name="circuit-10"></a>
### SPI header · 10 pads · 2.54 mm · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · SPI header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0659](../functional_block_connector_header/example/example_0659/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP3 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B17 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0662](../functional_block_connector_header/example/example_0662/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-11"></a>
### UART header · JP2 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0660](../functional_block_connector_header/example/example_0660/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-12"></a>
### Host breakout header · 6 pads · 2.54 mm · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Host breakout header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0661](../functional_block_connector_header/example/example_0661/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP6 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B19 · Power and control header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0664](../functional_block_connector_header/example/example_0664/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-13"></a>
### GPIO header · JP4 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0663](../functional_block_connector_header/example/example_0663/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-14"></a>
### U fl · U$35 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B20 · U fl · U$35](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rf](../../navigation/functional_block/connector/rf/README.md) / [u_fl](../../navigation/functional_block/connector/rf/u_fl/README.md) / [example_0003](../functional_block_connector_rf_u_fl/example/example_0003/README.md) | [U$35 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-15"></a>
### Switch · SW1 · SPST_TACT-EVQQ2

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0217](../functional_block_input_switch/example/example_0217/README.md) | [SW1 SPST_TACT-EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |

<a name="circuit-16"></a>
### 74hc4050 · U3 · 74HC4050D

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 74hc4050 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0021](../functional_block_level_translation_integrated_74hc4050/example/example_0021/README.md)<br>↳ Local bypass · C7 10µF · 3.3V to GND (inferred, 2.50 mm) | [U3 74HC4050D](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) |
| [B25 · Local bypass for U3 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0726](../functional_block_power_supply_bypass/example/example_0726/README.md) | [C7 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-17"></a>
### Buffer · IC1 · 74AHC1G125

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Buffer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0012](../functional_block_logic_buffer/example/example_0012/README.md) | [IC1 74AHC1G125](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125) |

<a name="circuit-18"></a>
### Removable · CN2 · microSD

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Removable · CN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0028](../functional_block_memory_removable/example/example_0028/README.md) | CN2 microSD (unmatched) |

<a name="circuit-19"></a>
### 3.3V rail bypass · 2 × 1µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0498](../functional_block_power_supply_bypass/example/example_0498/README.md) | [C4 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B27 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0498](../functional_block_power_supply_bypass/example/example_0498/README.md) | [C5 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-20"></a>
### Ferrite · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0059](../functional_block_power_supply_ferrite/example/example_0059/README.md) | FB1 Ferrite (unmatched) |

<a name="circuit-21"></a>
### Test contacts · SCL · SDA

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0188](../functional_block_test_contact/example/example_0188/README.md) | TP1 SCL (unmatched) |
| [B30 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=855594&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0189](../functional_block_test_contact/example/example_0189/README.md) | TP2 SDA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers SPI. IC1 gates the return path. L1 is DNP. Verify the selected RF path and ICSP links. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 210 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$36](oomp_normalized/presentation/functional_blocks.html#B12) | Arduino radio and card bus | SPI clock and data accompany radio and card selects, SPI_IRQ_3V and VBAT_EN_5V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | SPI and control | SPI clock, MOSI, MISO and CS reach the radio branch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | RXD_3V and TXD_3V reach U1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | SPI and control | SPI clock, MOSI, MISO and CS reach the radio branch. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Digital I/O | SD_CS, IRQ and VBAT_EN share the Arduino row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Power and control | +5V, ground and reset share the host row. |
<!-- catalogue-blocks:end -->
