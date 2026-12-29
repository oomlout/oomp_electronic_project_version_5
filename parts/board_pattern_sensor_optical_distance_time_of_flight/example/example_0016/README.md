<!-- pattern-examples:start -->
# Adafruit TMF8801 Time of Flight Sensor · example_0016

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd32da)

[<img src="../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bd32da modules">](../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/README.md#inside-the-board)

Source · adafruit · bd32da · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0155/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0238/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0048/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3<br>Input bypass C4 · Output bypass C5 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tmf8801/README.md) | U2 · TMF8801<br>Local bypass C1 · Local bypass C2 (inferred) | [B6](../../../functional_block_sensor_optical_tmf8801/example/example_0001/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0250/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B8](../../../functional_block_configuration_strap/example/example_0317/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | 2 × 1 pads | [B9](../../../functional_block_connector_header/example/example_0970/README.md), [B10](../../../functional_block_connector_header/example/example_0971/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D2 · GREEN | [B11](../../../functional_block_indicator_status/example/example_0311/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 0.1uF | [B13](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
<!-- pattern-examples:end -->
