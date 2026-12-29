# Hardware/MicroMod-LoRa-1W-Function-Board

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

OOMP matched **17 of 26 eligible references (65.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C13 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D5 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1 | 1 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R16, R17, R18, R19 | 5 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| E1 | RP-SMA | SMA-EDGE-SMD | No supported OOMP component family could be inferred. |
| J11 | MICROMOD_FUNCTION_STANDARD | M.2-CARD-E-22_FUNCTION_STANDARD | No supported OOMP component family could be inferred. |
| Q2 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q6 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q8 | 5.8A/30V/35mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q9 | 5.8A/30V/35mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | EEPROM | SO08 | No supported OOMP component family could be inferred. |
| U4 | E19-915M30S | E19-915MS1W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Function_LoRa_1W)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_function_lo_ra_1_w_micro_mod_lo_ra_1_w_function_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [lora](../../navigation/board_pattern/radio/lora/README.md) / [example_0007](../board_pattern_radio_lora/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod Lo Ra 1 W Function Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0967/README.md) · [SPI](../interface_digital_spi/example/example_0423/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0784/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0873/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0866/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0345/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Load switch](#circuit-1) | [Indicator](#circuit-2) | [Rail bias](#circuit-3) | [Resistor](#circuit-4) | [Radio](#circuit-5) | [Strap](#circuit-6) | [Coaxial](#circuit-7) | [Micromod](#circuit-8) | [Eeprom](#circuit-9) | [5V rail bypass](#circuit-10) | [3.3V rail bypass](#circuit-11)

<a name="circuit-1"></a>
### Load switch · 2 × 20V/4.2A/52mΩ/1.4W

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0026](../functional_block_power_supply_load_switch/example/example_0026/README.md) | Q2 20V/4.2A/52mΩ/1.4W (unmatched) · Q8 5.8A/30V/35mΩ (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Load switch · Q6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0027](../functional_block_power_supply_load_switch/example/example_0027/README.md) | Q6 20V/4.2A/52mΩ/1.4W (unmatched) · Q9 5.8A/30V/35mΩ (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Indicator · D5 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0351](../functional_block_indicator_status_power/example/example_0351/README.md) | [D5 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR_LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### Rail bias · 5 × 100k · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2057](../functional_block_analog_rail_bias/example/example_2057/README.md) | [R16 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B5 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2058](../functional_block_analog_rail_bias/example/example_2058/README.md) | [R17 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2059](../functional_block_analog_rail_bias/example/example_2059/README.md) | [R18 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Rail bias · R19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2060](../functional_block_analog_rail_bias/example/example_2060/README.md) | [R19 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B8 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2061](../functional_block_analog_rail_bias/example/example_2061/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0976](../functional_block_analog_rail_bias/example/example_0976/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Resistor · R2 · 470

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1310](../functional_block_analog_resistor/example/example_1310/README.md) | [R2 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-5"></a>
### Radio · U4 · E19-915M30S

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Radio · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [e19](../../navigation/functional_block/communication/radio/e19/README.md) / [example_0001](../functional_block_communication_radio_e19/example/example_0001/README.md)<br>↳ Local bypass · C13 0.22uF · 5V to GND (inferred, 3.05 mm) | U4 E19-915M30S (unmatched) |
| [B20 · Local bypass for U4 (inferred) · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1422](../functional_block_power_supply_bypass/example/example_1422/README.md) | [C13 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-6"></a>
### Strap · JUMPER-COMBO_2_NC_TRACE · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Strap · MEAS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1097](../functional_block_configuration_strap/example/example_1097/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B13 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0530](../functional_block_configuration_strap/example/example_0530/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-7"></a>
### Coaxial · E1 · RP-SMA

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Coaxial · E1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0025](../functional_block_connector_coaxial/example/example_0025/README.md) | E1 RP-SMA (unmatched) |

<a name="circuit-8"></a>
### Micromod · J11 · MICROMOD_FUNCTION_STANDARD

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Micromod · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [example_0008](../functional_block_connector_micromod/example/example_0008/README.md) | J11 MICROMOD_FUNCTION_STANDARD (unmatched) |

<a name="circuit-9"></a>
### Eeprom · U1 · EEPROM

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0023](../functional_block_memory_eeprom/example/example_0023/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 2.73 mm) | U1 EEPROM (unmatched) |
| [B19 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### 5V rail bypass · 0.1uF · 10uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1421](../functional_block_power_supply_bypass/example/example_1421/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · 5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1423](../functional_block_power_supply_bypass/example/example_1423/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B22 · 5V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1424](../functional_block_power_supply_bypass/example/example_1424/README.md) | C8 47uF (unmatched) |

<a name="circuit-11"></a>
### 3.3V rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f350ea&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J11 SPI_COPI feeds U4 SDI. SDO returns on SPI_CIPO. RXEN and TXEN have separate pull-downs. MEAS links VCC to 5V.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 130 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
