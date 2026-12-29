<!-- pattern-examples:start -->
# Adafruit TSL2585 Digital UVA and Ambient Light Sensor - STEMMA QT · example_0009

[board_pattern_sensor_optical_ultraviolet](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_pcb_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5e3d2)

[<img src="../../../oomp_project_github_adafruit_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_pcb_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b5e3d2 modules">](../../../oomp_project_github_adafruit_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_pcb_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · b5e3d2 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_pcb_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0146/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0163/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0031/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) | U1 · AP7312-3.3/1.8<br>Input bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_ap7312/example/example_0008/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tsl2585/README.md) | U2 · TSL2585<br>Local bypass C1 · Local bypass C3 (inferred) | [B5](../../../functional_block_sensor_optical_tsl2585/example/example_0001/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0661/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · 1N4148 | [B6](../../../functional_block_analog_diode/example/example_0245/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0548/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0538/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0539/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B10](../../../functional_block_configuration_strap/example/example_0201/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B11](../../../functional_block_indicator_status/example/example_0189/README.md) |
<!-- pattern-examples:end -->
