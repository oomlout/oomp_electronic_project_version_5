<!-- pattern-examples:start -->
# Adafruit MPR121 Capacitive Touch Shield Original · example_0009

[board_pattern_input_touch](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=598fea)

[<img src="../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current/oomp_normalized/presentation/module_square.svg" width="540" alt="598fea modules">](../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current/README.md#inside-the-board)

Source · adafruit · 598fea · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mpr121_capacitive_touch_shield_pcb_adafruit_mpr121_capacitive_touch_shield_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · RED | [B1](../../../functional_block_indicator_activity/example/example_0309/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0022/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0023/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) | U4 · MIC5225-3.3<br>Input bypass C5 · Output bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0014/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 0.1uF | [B5](../../../functional_block_analog_capacitor/example/example_0532/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 75K | [B6](../../../functional_block_analog_rail_bias/example/example_0639/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R6 · 75K | [B7](../../../functional_block_configuration_address_bias/example/example_0031/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$41 · 38 pads · 2.54 mm | [B8](../../../functional_block_connector_arduino/example/example_0011/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | 12 × ALLIGATORCLIP_MICRO | [B9](../../../functional_block_connector_contact/example/example_0026/README.md), [B10](../../../functional_block_connector_contact/example/example_0036/README.md), [B11](../../../functional_block_connector_contact/example/example_0037/README.md), [B12](../../../functional_block_connector_contact/example/example_0027/README.md), [B13](../../../functional_block_connector_contact/example/example_0028/README.md), [B14](../../../functional_block_connector_contact/example/example_0029/README.md), [B15](../../../functional_block_connector_contact/example/example_0030/README.md), [B16](../../../functional_block_connector_contact/example/example_0031/README.md), [B17](../../../functional_block_connector_contact/example/example_0032/README.md), [B18](../../../functional_block_connector_contact/example/example_0033/README.md), [B19](../../../functional_block_connector_contact/example/example_0034/README.md), [B20](../../../functional_block_connector_contact/example/example_0035/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 8 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_0865/README.md), [B37](../../../functional_block_connector_header/example/example_0869/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 14 × 1 pads | [B22](../../../functional_block_connector_header/example/example_0481/README.md), [B23](../../../functional_block_connector_header/example/example_0482/README.md), [B24](../../../functional_block_connector_header/example/example_0491/README.md), [B25](../../../functional_block_connector_header/example/example_0492/README.md), [B26](../../../functional_block_connector_header/example/example_0493/README.md), [B27](../../../functional_block_connector_header/example/example_0494/README.md), [B28](../../../functional_block_connector_header/example/example_0484/README.md), [B29](../../../functional_block_connector_header/example/example_0485/README.md), [B30](../../../functional_block_connector_header/example/example_0486/README.md), [B31](../../../functional_block_connector_header/example/example_0483/README.md), [B32](../../../functional_block_connector_header/example/example_0487/README.md), [B33](../../../functional_block_connector_header/example/example_0488/README.md), [B34](../../../functional_block_connector_header/example/example_0489/README.md), [B35](../../../functional_block_connector_header/example/example_0490/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP8 · 6 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_0868/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP4 · 8 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_0456/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW2 · SPST_TACT-EVQQ2 | [B39](../../../functional_block_input_switch/example/example_0155/README.md) |
| [Touch](../../../../navigation/functional_block/input/touch/mpr121/README.md) | U2 · MPR121 | [B40](../../../functional_block_input_touch_mpr121/example/example_0005/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 0.1uF | [B41](../../../functional_block_power_supply_bypass/example/example_0503/README.md) |
<!-- pattern-examples:end -->
