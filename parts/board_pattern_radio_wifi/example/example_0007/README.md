<!-- pattern-examples:start -->
# Adafruit Air Lift Shield · example_0007

[board_pattern_radio_wifi](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c14ced)

[<img src="../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c14ced modules">](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/README.md#inside-the-board)

Source · adafruit · c14ced · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_airlift_shield_pcb_adafruit_air_lift_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R4 · 10K | [B1](../../../functional_block_configuration_resistor_network/example/example_0247/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 10K | [B2](../../../functional_block_communication_i2c_pullups/example/example_0072/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | IC4 · AP2112-3.3<br>Input bypass C3 · Output bypass C1 | [B3](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0037/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B4](../../../functional_block_analog_rail_bias/example/example_0562/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 1K | [B5](../../../functional_block_analog_resistor/example/example_0290/README.md), [B6](../../../functional_block_analog_resistor/example/example_0291/README.md), [B7](../../../functional_block_analog_resistor/example/example_0292/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · BSS138 | [B8](../../../functional_block_analog_transistor/example/example_0072/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | X2 · ESP32_WROOM32 | [B9](../../../functional_block_communication_radio/example/example_0005/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × SOLDERJUMPERCLOSED · 3 × SOLDERJUMPER + 6 more | [B10](../../../functional_block_configuration_strap/example/example_0164/README.md), [B11](../../../functional_block_configuration_strap/example/example_0172/README.md), [B12](../../../functional_block_configuration_strap/example/example_0165/README.md), [B13](../../../functional_block_configuration_strap/example/example_0166/README.md), [B14](../../../functional_block_configuration_strap/example/example_0167/README.md), [B15](../../../functional_block_configuration_strap/example/example_0168/README.md), [B16](../../../functional_block_configuration_strap/example/example_0320/README.md), [B17](../../../functional_block_configuration_strap/example/example_0321/README.md), [B18](../../../functional_block_configuration_strap/example/example_0322/README.md), [B19](../../../functional_block_configuration_strap/example/example_0323/README.md), [B20](../../../functional_block_configuration_strap/example/example_0324/README.md), [B21](../../../functional_block_configuration_strap/example/example_0325/README.md), [B22](../../../functional_block_configuration_strap/example/example_0326/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 8 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_0865/README.md), [B35](../../../functional_block_connector_header/example/example_0998/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 9 × 1 pads | [B24](../../../functional_block_connector_header/example/example_0992/README.md), [B25](../../../functional_block_connector_header/example/example_0585/README.md), [B26](../../../functional_block_connector_header/example/example_0586/README.md), [B27](../../../functional_block_connector_header/example/example_0993/README.md), [B28](../../../functional_block_connector_header/example/example_0994/README.md), [B29](../../../functional_block_connector_header/example/example_0995/README.md), [B30](../../../functional_block_connector_header/example/example_0996/README.md), [B31](../../../functional_block_connector_header/example/example_0997/README.md), [B33](../../../functional_block_connector_header/example/example_0589/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | JP8 · 1 pads | [B32](../../../functional_block_connector_header/example/example_0970/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP4 · 6 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_0590/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_0999/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | M1 · 38 pads · 2.54 mm | [B37](../../../functional_block_connector_header_arduino/example/example_0007/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · RGB PLCC | [B38](../../../functional_block_indicator_status/example/example_0328/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW2 · Tactile | [B39](../../../functional_block_input_switch/example/example_0331/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U2 · 74HC4050 | [B40](../../../functional_block_level_translation_integrated_74hc4050/example/example_0029/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC1 · 74AHC1G125 | [B41](../../../functional_block_logic_buffer/example/example_0022/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · microSd | [B42](../../../functional_block_memory_removable/example/example_0044/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 10uF · 1uF | [B43](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0229/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/README.md) | ECC1 · ATECC108 | [B48](../../../functional_block_security_authentication/example/example_0004/README.md) |
<!-- pattern-examples:end -->
