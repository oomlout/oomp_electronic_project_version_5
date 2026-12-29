<!-- pattern-examples:start -->
# sparkfun esp32 environment sensor shield · example_0001

[board_pattern_sensor_environmental_multi_parameter](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac)

[<img src="../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0322ac modules">](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/README.md#inside-the-board)

Source · sparkfun · 0322ac · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R13 · 4.7k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0115/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bme280/README.md) | U1 · BME280<br>Local bypass C1 · Local bypass C4 | [B2](../../../functional_block_sensor_environmental_bme280/example/example_0010/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ccs811/README.md) | U2 · CCS811<br>Local bypass C2 | [B3](../../../functional_block_sensor_environmental_ccs811/example/example_0004/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/apds9301/README.md) | U3 · APDS-9301<br>Local bypass C6 | [B4](../../../functional_block_sensor_optical_apds9301/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1.0uF | [B5](../../../functional_block_analog_capacitor/example/example_0765/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0766/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 2 × 10k + 1 more | [B7](../../../functional_block_analog_rail_bias/example/example_0820/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0821/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0822/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0823/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0824/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0825/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 100k | [B8](../../../functional_block_configuration_address_bias/example/example_0038/README.md), [B9](../../../functional_block_configuration_address_bias/example/example_0043/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 10k · DNP | [B15](../../../functional_block_analog_resistor/example/example_0460/README.md), [B16](../../../functional_block_analog_resistor/example/example_0461/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP4 · JUMPER-SMT_2_NC_TRACE_SILK | [B17](../../../functional_block_configuration_strap/example/example_0455/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × JUMPER-SMT_2_NO_SILK · JUMPER-SMT_3_NO_SILK | [B18](../../../functional_block_configuration_address/example/example_0137/README.md), [B19](../../../functional_block_configuration_address/example/example_0145/README.md), [B20](../../../functional_block_configuration_address/example/example_0138/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 2 × 3 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1328/README.md), [B22](../../../functional_block_connector_header/example/example_1329/README.md) |
| [Host breakout header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 4 × 20 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_1330/README.md), [B24](../../../functional_block_connector_header/example/example_1331/README.md), [B25](../../../functional_block_connector_header/example/example_1331/README.md), [B28](../../../functional_block_connector_header/example/example_1330/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 20 pads · 2.54 mm · 4 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1332/README.md), [B29](../../../functional_block_connector_header/example/example_1517/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J4 · 20 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_1333/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/README.md) | B1 · 40 pads | [B30](../../../functional_block_connector_host_esp32/example/example_0002/README.md) |
| [Modular](../../../../navigation/functional_block/connector/modular/README.md) | WEATHER_METER-RAIN · WEATHER_METER-WIND | [B31](../../../functional_block_connector_modular/example/example_0008/README.md), [B32](../../../functional_block_connector_modular/example/example_0009/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | J7 · CONN_03SCREW-NS | [B33](../../../functional_block_connector_terminal/example/example_0156/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | U4 · TVS Diode | [B34](../../../functional_block_protection_transient_suppression/example/example_0023/README.md) |
<!-- pattern-examples:end -->
