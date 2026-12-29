<!-- pattern-examples:start -->
# MCP73871 Solar Charger v4 · example_0023

[board_pattern_power_battery_charger](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b00aaf)

[<img src="../../../oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b00aaf modules">](../../../oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/README.md#inside-the-board)

Source · adafruit · b00aaf · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73871/README.md) | IC1 · MCP73871 | [B1](../../../functional_block_battery_charger_mcp73871/example/example_0001/README.md) |
| [Input sense](../../../../navigation/functional_block/battery/input_sense/README.md) | R2 · 270K | [B2](../../../functional_block_battery_input_sense/example/example_0001/README.md) |
| [Temperature sense](../../../../navigation/functional_block/battery/temperature_sense/README.md) | R5 · 1K | [B3](../../../functional_block_battery_temperature_sense/example/example_0006/README.md) |
| [Power good](../../../../navigation/functional_block/indicator/status/power_good/README.md) | PWR0 · RED | [B4](../../../functional_block_indicator_status_power_good/example/example_0005/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | ORANGE · GREEN | [B5](../../../functional_block_indicator_status_charge/example/example_0011/README.md), [B6](../../../functional_block_indicator_status_charge/example/example_0012/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | 100K · 2K | [B7](../../../functional_block_battery_charge_program/example/example_0013/README.md), [B8](../../../functional_block_battery_charge_program/example/example_0014/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | 2 × 2 pads · 2 mm | [B9](../../../functional_block_connector_battery/example/example_0028/README.md), [B15](../../../functional_block_connector_power/example/example_0011/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0901/README.md), [B11](../../../functional_block_connector_header/example/example_0902/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP3 · 2 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0903/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP5 · 3 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0904/README.md) |
| [Power](../../../../navigation/functional_block/connector/power/README.md) | CN1 · DCIN | [B14](../../../functional_block_connector_power/example/example_0010/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN4 · USBMINIBLARGE | [B16](../../../functional_block_connector_usb/example/example_0128/README.md) |
| [Rail isolation](../../../../navigation/functional_block/power_supply/rail_isolation/README.md) | R1 · 0 | [B17](../../../functional_block_power_supply_rail_isolation/example/example_0004/README.md) |
| [Series diode](../../../../navigation/functional_block/protection/series_diode/README.md) | D1 · MBR120VLSFT1G | [B18](../../../functional_block_protection_series_diode/example/example_0003/README.md) |
<!-- pattern-examples:end -->
