# Hardware/Gator_rtc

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

OOMP matched **10 of 15 eligible references (66.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BT1 | 1 | [`electronic_battery_coin_cell_6_8_mm_maxell_ml414h`](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R4, R5, R8, R9, R10 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D5 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| S2 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U3 | RV-3028 | RV-3028 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_rtc)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_rtc_gator_rtc_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [realtime](../../navigation/board_pattern/clock/realtime/README.md) / [example_0014](../board_pattern_clock_realtime/example/example_0014/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Gator rtc modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0938/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0442/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0840/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0333/README.md) |

[MOSFET](#circuit-1) | [Backup](#circuit-2) | [Pullups · I²C](#circuit-3) | [Realtime](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Contact](#circuit-7) | [Switch](#circuit-8) | [Clamp](#circuit-9)

<a name="circuit-1"></a>
### MOSFET · Q2 · 2.5A/30V/105mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MOSFET · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [example_0008](../functional_block_power_supply_mosfet/example/example_0008/README.md) | [Q2 2.5A/30V/105mΩ](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · D2 3.6V (unmatched) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Backup · BT1 · ML414H_IV01E_BATTERY

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backup · BT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0029](../functional_block_battery_backup/example/example_0029/README.md) | [BT1 ML414H_IV01E_BATTERY](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) · [R7 470](https://oom.lt/electronic_resistor_0603_470_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Pullups · I²C · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0325](../functional_block_communication_i2c_pullups/example/example_0325/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Realtime · U3 · RV-3028

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Realtime · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [rv3028](../../navigation/functional_block/clock/realtime/rv3028/README.md) / [example_0001](../functional_block_clock_realtime_rv3028/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND | U3 RV-3028 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · R9 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2006](../functional_block_analog_rail_bias/example/example_2006/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Resistor · R10 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1298](../functional_block_analog_resistor/example/example_1298/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Contact · 8 × GATORGATOR_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J10 GATORGATOR_MINI (unmatched) |
| [B8 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B9 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B10 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0437](../functional_block_connector_contact/example/example_0437/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B11 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B12 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B13 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J8 GATORGATOR_MINI (unmatched) |
| [B14 · Contact · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0437](../functional_block_connector_contact/example/example_0437/README.md) | J9 GATORGATOR_MINI (unmatched) |

<a name="circuit-8"></a>
### Switch · S2 · MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0710](../functional_block_input_switch/example/example_0710/README.md) | S2 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL (unmatched) |

<a name="circuit-9"></a>
### Clamp · 2 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Clamp · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [example_0006](../functional_block_protection_clamp/example/example_0006/README.md) | D4 3.6V (unmatched) |
| [B17 · Clamp · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb1a4c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [example_0007](../functional_block_protection_clamp/example/example_0007/README.md) | D5 3.6V (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S2 pulls EVI low. R7 couples BT1 to VBACKUP. D4 and D5 shunt SDA and SCL to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 47 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
