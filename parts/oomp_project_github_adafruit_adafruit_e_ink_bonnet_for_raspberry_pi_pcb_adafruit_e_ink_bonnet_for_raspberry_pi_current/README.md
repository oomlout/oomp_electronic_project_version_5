# Adafruit E-Ink Bonnet for Raspberry Pi rev B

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

OOMP matched **29 of 40 eligible references (72.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 80 other references. The PCB contains 85 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C7, C15 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6, C8, C16, C22, C23, C24 | 8 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_schottky_sod_123_onsemi_mbr0540`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| JP1, JP2, JP3 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_0_47_ohm`](https://oom.lt/electronic_resistor_0603_0_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t`](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E$1 | — | THINKINK_1.25IN | No supported OOMP component family could be inferred. |
| EINK1 | EINK_24PIN_CONNECTOR | EINK_24PIN | No supported OOMP component family could be inferred. |
| L1 | 10uH | INDUCTOR_4X4MM_NR401 | Component family was inferred, but package size was not. |
| Q5 | IRLML0100 | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | 3 ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SPKR0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| SW1 | EVQQ | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| SW2 | EVQQ | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| SW3 | SPDT_VERT | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| X1 | JST PH 3P | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-E-Ink-Bonnet-for-Raspberry-Pi-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [e_paper](../../navigation/board_pattern/display/e_paper/README.md) / [example_0003](../board_pattern_display_e_paper/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit E Ink Bonnet for Raspberry Pi modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0001/README.md) · [I²C](../interface_digital_i2c/example/example_0049/README.md) · [SPI](../interface_digital_spi/example/example_0015/README.md) · [UART](../interface_digital_uart/example/example_0023/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0001/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0017/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0023/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0035/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0015/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[E paper](#circuit-1) | [Display bias](#circuit-2) | [Amplifier](#circuit-3) | [I²C · JST SH](#circuit-4) | [Pullups · I²C](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [GPIO · JST PH](#circuit-8) | [Power header](#circuit-9) | [Return only header](#circuit-10) | [GPIO header](#circuit-11) | [Terminal](#circuit-12) | [Switch](#circuit-13) | [3.3V rail bypass](#circuit-14)

<a name="circuit-1"></a>
### E paper · EINK1 · EINK_24PIN_CONNECTOR

| Circuit and taxonomy | Components |
|---|---|
| [B1 · E paper · EINK1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [e_paper](../../navigation/functional_block/display/e_paper/README.md) / [example_0003](../functional_block_display_e_paper/example/example_0003/README.md) | EINK1 EINK_24PIN_CONNECTOR (unmatched) · [C16 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C22 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C23 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C24 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Display bias · Q5 · IRLML0100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Display bias · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [display_bias](../../navigation/functional_block/power_supply/display_bias/README.md) / [example_0002](../functional_block_power_supply_display_bias/example/example_0002/README.md) | Q5 IRLML0100 (unmatched) · L1 10uH (unmatched) · [D1 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [D3 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) · [C5 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C7 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · R1 3 ohm (unmatched) · [R6 0.47ohm](https://oom.lt/electronic_resistor_0603_0_47_ohm) · SW3 SPDT_VERT (unmatched) |

<a name="circuit-3"></a>
### Amplifier · U1 · MAX98357A

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0001](../functional_block_audio_amplifier/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · +5V to GND (inferred, 1.54 mm)<br>↳ Local bypass · C2 10uF · +5V to GND (inferred, 2.64 mm) | [U1 MAX98357A](https://oom.lt/electronic_ic_amplifier_class_d_i2s_mono_tqfn_16_maxim_integrated_max98357aete_t) · [R4 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · GAIN0 SOLDERJUMPERCLOSED (unmatched) |
| [B17 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0482](../functional_block_power_supply_bypass/example/example_0482/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### I²C · JST SH · CONN2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C · JST SH · CONN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0013](../functional_block_connector_i2c_stemma_qt/example/example_0013/README.md)<br>CONN2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [CONN2 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |

<a name="circuit-5"></a>
### Pullups · I²C · R7 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullups · I²C · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0004](../functional_block_communication_i2c_pullups/example/example_0004/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Rail bias · 2 × 100K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0021](../functional_block_analog_rail_bias/example/example_0021/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0022](../functional_block_analog_rail_bias/example/example_0022/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-7"></a>
### Resistor · R5 · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0052](../functional_block_analog_resistor/example/example_0052/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-8"></a>
### GPIO · JST PH · X1 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0001](../functional_block_connector_contact/example/example_0001/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [jst](../../navigation/functional_block/connector/gpio/jst/README.md) / [ph](../../navigation/functional_block/connector/gpio/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/gpio/jst/ph/2_mm/README.md) | X1 JST PH 3P (unmatched) |

<a name="circuit-9"></a>
### Power header · 2 × 5 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0050](../functional_block_connector_header/example/example_0050/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B11 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0051](../functional_block_connector_header/example/example_0051/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-10"></a>
### Return only header · JP3 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Return only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0052](../functional_block_connector_header/example/example_0052/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP3 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-11"></a>
### GPIO header · RPI1 · 82 pads

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0002](../functional_block_connector_host_raspberry_pi/example/example_0002/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |

<a name="circuit-12"></a>
### Terminal · SPKR0 · 3.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Terminal · SPKR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0029](../functional_block_connector_terminal/example/example_0029/README.md) | SPKR0 3.5mm (unmatched) |

<a name="circuit-13"></a>
### Switch · 2 × EVQQ

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0193](../functional_block_input_switch/example/example_0193/README.md) | SW1 EVQQ (unmatched) |
| [B16 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0012](../functional_block_input_switch/example/example_0012/README.md) | SW2 EVQQ (unmatched) |

<a name="circuit-14"></a>
### 3.3V rail bypass · 10uF · 10uF/16V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · 3.3V rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0449](../functional_block_power_supply_bypass/example/example_0449/README.md) | [C15 10uF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R5 joins MOSI and MISO. SW3 selects the RESE branch. BCLK and LRCLK feed U1, whose VO pair reaches SPKR0.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 239 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B4) | Pi expansion | EPD controls and SPI share this row with BCLK/LRCLK/DIN, SCL/SDA, RXD/TXD and GPIO. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Power rails | Shared contacts on +5V. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Power rails | Shared contacts on 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Ground access | Shared contacts on GND. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi e-paper and audio I/O | EPD_CS, EPD_DC, EPD_RST and EPD_BUSY accompany SPI and the BCLK, LRCLK and DIN audio path. |
<!-- catalogue-blocks:end -->
