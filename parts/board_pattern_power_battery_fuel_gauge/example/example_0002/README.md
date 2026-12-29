<!-- pattern-examples:start -->
# Adafruit LC709203 F Li Poly Li Ion Fuel Gauge and Battery Monitor · example_0002

[board_pattern_power_battery_fuel_gauge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f4570)

[<img src="../../../oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3f4570 modules">](../../../oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/README.md#inside-the-board)

Source · adafruit · 3f4570 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [LED link](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B1](../../../functional_block_indicator_status_power/example/example_0031/README.md) |
| [Temperature sense](../../../../navigation/functional_block/battery/temperature_sense/README.md) | R1 · 10K | [B2](../../../functional_block_battery_temperature_sense/example/example_0004/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0054/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B4](../../../functional_block_configuration_resistor_network/example/example_0075/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/lc709203f/README.md) | IC1 · LC709203F<br>Local bypass C1 (inferred) | [B5](../../../functional_block_battery_fuel_gauge_lc709203f/example/example_0001/README.md), [B8](../../../functional_block_power_supply_bypass/example/example_0305/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | 2 × 2 pads · 2 mm | [B6](../../../functional_block_connector_battery/example/example_0011/README.md), [B7](../../../functional_block_connector_battery/example/example_0011/README.md) |
<!-- pattern-examples:end -->
