<!-- pattern-examples:start -->
# Capacitive Soil Sensor · example_0007

[board_pattern_sensor_moisture_soil](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef5a9d)

[<img src="../../../oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ef5a9d modules">](../../../oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/README.md#inside-the-board)

Source · soldered_electronics · ef5a9d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_capacitive_soil_sensor_hardware_design_sensor_capacitive_soil_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Timer](../../../../navigation/functional_block/clock/timer/tlc555/README.md) | U1 · TLC555CD<br>Local bypass C3 | [B1](../../../functional_block_clock_timer_tlc555/example/example_0002/README.md) |
| [Capacitive sensor](../../../../navigation/functional_block/sensor/capacitive/soil/README.md) | PAD1 · PAD_2x1.5 | [B2](../../../functional_block_sensor_capacitive_soil/example/example_0001/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/sgm358/README.md) | U2 · SGM358YMS/TR<br>Local bypass C8 | [B3](../../../functional_block_analog_amplifier_sgm358/example/example_0001/README.md) |
| [Reference filter](../../../../navigation/functional_block/analog/reference_filter/README.md) | R8 · tc33x-2-103e | [B4](../../../functional_block_analog_reference_filter/example/example_0006/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | K1 · 3 pads | [B5](../../../functional_block_connector_header/example/example_1317/README.md) |
<!-- pattern-examples:end -->
