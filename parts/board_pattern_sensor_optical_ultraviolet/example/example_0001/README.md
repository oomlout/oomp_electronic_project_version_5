<!-- pattern-examples:start -->
# Adafruit AS7331 UV UVA UVB UVC Sensor · example_0001

[board_pattern_sensor_optical_ultraviolet](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47)

[<img src="../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0d1b47 modules">](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/README.md#inside-the-board)

Source · adafruit · 0d1b47 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0015/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0015/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0048/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U1 · AP2127K-3.3<br>Input bypass C2 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0021/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/as7331/README.md) | U2 · AS7331-AQFT<br>Local bypass C1 · Local bypass C3 · Local bypass C4 (inferred) | [B6](../../../functional_block_sensor_optical_as7331/example/example_0001/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10 · 3.3M | [B7](../../../functional_block_analog_rail_bias/example/example_0026/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0027/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B9](../../../functional_block_configuration_address/example/example_0006/README.md), [B10](../../../functional_block_configuration_address/example/example_0007/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B11](../../../functional_block_configuration_strap/example/example_0010/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B12](../../../functional_block_indicator_status/example/example_0189/README.md) |
<!-- pattern-examples:end -->
