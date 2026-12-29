<!-- pattern-examples:start -->
# Adafruit Ultimate GPS HAT · example_0001

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_hat_pcb_adafruit_ultimate_gps_hat_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1273b3)

[<img src="../../../oomp_project_github_adafruit_adafruit_ultimate_gps_hat_pcb_adafruit_ultimate_gps_hat_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1273b3 modules">](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_hat_pcb_adafruit_ultimate_gps_hat_current/README.md#inside-the-board)

Source · adafruit · 1273b3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_hat_pcb_adafruit_ultimate_gps_hat_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Eeprom](../../../../navigation/functional_block/memory/eeprom/cat24c32/README.md) | U1 · CAT24C32 | [B1](../../../functional_block_memory_eeprom_cat24c32/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | LED1 · RED | [B2](../../../functional_block_indicator_activity/example/example_0025/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · CR1220 | [B3](../../../functional_block_battery_coin_cell/example/example_0014/README.md) |
| [Gps](../../../../navigation/functional_block/communication/gps/README.md) | U2 · FGPMMOPA6H<br>Local bypass C1 (inferred) | [B4](../../../functional_block_communication_gps/example/example_0001/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0154/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ2 · PPS | [B5](../../../functional_block_configuration_strap/example/example_0025/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | CONN1 · 25 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_1200/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | JP1 · 1 pads | [B7](../../../functional_block_connector_header/example/example_0106/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 · 2 × 20 · 2.54 mm | [B8](../../../functional_block_connector_host_raspberry_pi/example/example_0003/README.md) |
| [U fl](../../../../navigation/functional_block/connector/rf/u_fl/README.md) | U$20 · U.FL | [B9](../../../functional_block_connector_rf_u_fl/example/example_0001/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · Ferrite | [B12](../../../functional_block_power_supply_ferrite/example/example_0002/README.md) |
<!-- pattern-examples:end -->
