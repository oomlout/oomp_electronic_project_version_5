<!-- pattern-examples:start -->
# Spark Fun Photon Weather Shield · example_0003

[board_pattern_sensor_environmental_weather](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f)

[<img src="../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6d244f modules">](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/README.md#inside-the-board)

Source · sparkfun · 6d244f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 3 × 250mA/100V | [B1](../../../functional_block_protection_transient_suppression/example/example_0055/README.md), [B2](../../../functional_block_protection_transient_suppression/example/example_0056/README.md), [B3](../../../functional_block_protection_transient_suppression/example/example_0057/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 10K | [B4](../../../functional_block_communication_i2c_pullups/example/example_0207/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U1 · 3.3V MIC5205<br>Output bypass C1 · Output bypass C14 · Output bypass C2 | [B5](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0010/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/htu21d/README.md) | U2 · HTU21D<br>Local bypass C7 | [B6](../../../functional_block_sensor_environmental_htu21d/example/example_0001/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/mpl3115a2/README.md) | U3 · MPL3115A2LGA8<br>Local bypass C5 · Local bypass C8 (inferred) | [B7](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0004/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1148/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B8](../../../functional_block_analog_capacitor/example/example_1185/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1186/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 1K · 2 × 4.7K | [B10](../../../functional_block_analog_rail_bias/example/example_1397/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1398/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1399/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1400/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1401/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-PAD-2-NC_BY_TRACE · JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL | [B15](../../../functional_block_configuration_strap/example/example_0728/README.md), [B16](../../../functional_block_configuration_strap/example/example_0729/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | 5.5x2.1mm Barrel · M023.5MM | [B17](../../../functional_block_connector_contact/example/example_0254/README.md), [B18](../../../functional_block_connector_contact/example/example_0255/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2042/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP4 · 4 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2043/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP3 · 3 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2044/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 3 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2045/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | JP9 · 48 pads | [B23](../../../functional_block_connector_host_photon/example/example_0003/README.md) |
| [Modular](../../../../navigation/functional_block/connector/modular/README.md) | 2 × RJ11 | [B24](../../../functional_block_connector_modular/example/example_0021/README.md), [B25](../../../functional_block_connector_modular/example/example_0022/README.md) |
<!-- pattern-examples:end -->
