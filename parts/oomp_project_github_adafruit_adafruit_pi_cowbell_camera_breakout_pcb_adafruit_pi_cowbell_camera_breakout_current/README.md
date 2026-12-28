# Adafruit PiCowbell Camera Breakout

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

OOMP matched **21 of 29 eligible references (72.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 109 other references. The PCB contains 95 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10, C11, C12, C13, C14 | 8 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6, C8 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_THM | PICOWBELL_THM | Component family was inferred, but package size was not. |
| OSC1 | 16MHz 3.3V Oscillator | OSC_3.2X2.5MM | No supported OOMP component family could be inferred. |
| SW1 | SPST_RA | SPST_TACTILE_RA_2_4_3.5MM | No supported OOMP component family could be inferred. |
| SW2 | tact | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | TLV74315 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | TLV74328 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MOLEX_104031-0811 | No supported OOMP component family could be inferred. |
| X2 | CAMERA_OV2640_SLIM | OV2640FSL_SLIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiCowbell-Camera-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [camera](../../navigation/board_pattern/host_shield/camera/README.md) / [example_0001](../board_pattern_host_shield_camera/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Pi Cowbell Camera Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0872/README.md) · [SPI](../interface_digital_spi/example/example_0381/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0219/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0414/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0493/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0527/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0693/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0313/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0279/README.md) |

[Source select](#circuit-1) | [Reset bias](#circuit-2) | [I²C · JST SH](#circuit-3) | [Pullups · I²C](#circuit-4) | [Linear regulator](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Rail bias](#circuit-8) | [Signal link](#circuit-9) | [Strap](#circuit-10) | [Camera](#circuit-11) | [Pico](#circuit-12) | [Switch](#circuit-13) | [Removable](#circuit-14) | [3.3V rail bypass](#circuit-15) | [Ferrite](#circuit-16) | [Test contacts](#circuit-17)

<a name="circuit-1"></a>
### Source select · OSC1 · 16MHz 3.3V Oscillator

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Source select · OSC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [source_select](../../navigation/functional_block/clock/source_select/README.md) / [example_0001](../functional_block_clock_source_select/example/example_0001/README.md) | OSC1 16MHz 3.3V Oscillator (unmatched) · SJ2 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-2"></a>
### Reset bias · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0070](../functional_block_programming_reset_bias/example/example_0070/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0179](../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-4"></a>
### Pullups · I²C · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0075](../functional_block_communication_i2c_pullups/example/example_0075/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Linear regulator · U1 · TLV74315

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [vregsot23](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) / [example_0007](../functional_block_power_supply_linear_regulator_vregsot23/example/example_0007/README.md)<br>↳ Input bypass · C1 10uF · 3.3V to GND<br>↳ Input bypass · C2 10uF · 3.3V to GND<br>↳ Output bypass · C13 10uF · 1.5V to GND<br>↳ Output bypass · C14 10uF · 1.5V to GND<br>↳ Output bypass · C8 0.1uF · 1.5V to GND<br>↳ Output bypass · C9 1.0uF · 1.5V to GND | U1 TLV74315 (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U2 · TLV74328

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [vregsot23](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) / [example_0008](../functional_block_power_supply_linear_regulator_vregsot23/example/example_0008/README.md)<br>↳ Input bypass · C12 10uF · 3.3V to GND<br>↳ Input bypass · C4 0.1uF · 3.3V to GND<br>↳ Output bypass · C10 10uF · 2.8V to GND<br>↳ Output bypass · C3 10uF · 2.8V to GND<br>↳ Output bypass · C6 0.1uF · 2.8V to GND | U2 TLV74328 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Capacitor · C7 · 22pF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0484](../functional_block_analog_capacitor/example/example_0484/README.md) | [C7 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-8"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0608](../functional_block_analog_rail_bias/example/example_0608/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B9 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0609](../functional_block_analog_rail_bias/example/example_0609/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-9"></a>
### Signal link · SJ3 · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Signal link · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0021](../functional_block_configuration_signal_link/example/example_0021/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-10"></a>
### Strap · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0352](../functional_block_configuration_strap/example/example_0352/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-11"></a>
### Camera · X2 · CAMERA_OV2640_SLIM

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Camera · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [camera](../../navigation/functional_block/connector/camera/README.md) / [example_0003](../functional_block_connector_camera/example/example_0003/README.md) | X2 CAMERA_OV2640_SLIM (unmatched) |

<a name="circuit-12"></a>
### Pico · CB1 · PICOWBELL_THM

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Pico · CB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pico](../../navigation/functional_block/connector/pico/README.md) / [example_0005](../functional_block_connector_pico/example/example_0005/README.md) | CB1 PICOWBELL_THM (unmatched) |

<a name="circuit-13"></a>
### Switch · SPST_RA · tact

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0363](../functional_block_input_switch/example/example_0363/README.md) | SW1 SPST_RA (unmatched) |
| [B15 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0364](../functional_block_input_switch/example/example_0364/README.md) | SW2 tact (unmatched) |

<a name="circuit-14"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0047](../functional_block_memory_removable/example/example_0047/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-15"></a>
### 3.3V rail bypass · C11 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-16"></a>
### Ferrite · FB1 · ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0096](../functional_block_power_supply_ferrite/example/example_0096/README.md) | [FB1 ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) |

<a name="circuit-17"></a>
### Test contacts · TP1 · TESTPOINTROUND1.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0357](../functional_block_test_contact/example/example_0357/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ2 selects XCLK from OSC1 or AD0. X2 sends PCLK and DATA2 through DATA9 to CB1. X1 uses separate SPI and CARD_CS.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 156 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
<!-- catalogue-blocks:end -->
