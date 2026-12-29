<!-- pattern-examples:start -->
# Adafruit USB Li Ion Li Poly Charger · example_0001

[board_pattern_power_battery_charger](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bcb93)

[<img src="../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0bcb93 modules">](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/README.md#inside-the-board)

Source · adafruit · 0bcb93 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_usb_li_ion_li_poly_charger_pcb_adafruit_usb_li_ion_li_poly_charger_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73833/README.md) | U1 · MCP73833T-AMI/MF<br>Local bypass C2 | [B1](../../../functional_block_battery_charger_mcp73833/example/example_0001/README.md) |
| [Temperature sense](../../../../navigation/functional_block/battery/temperature_sense/README.md) | RT1 · 1K | [B2](../../../functional_block_battery_temperature_sense/example/example_0001/README.md) |
| [Power good](../../../../navigation/functional_block/indicator/status/power_good/README.md) | LED3 · Power-RED | [B3](../../../functional_block_indicator_status_power_good/example/example_0001/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | STAT1-ORANGE · STAT2-GREEN | [B4](../../../functional_block_indicator_status_charge/example/example_0001/README.md), [B5](../../../functional_block_indicator_status_charge/example/example_0002/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | R4 · PROG | [B6](../../../functional_block_battery_charge_program/example/example_0001/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | 2 × 2 pads · 2 mm | [B7](../../../functional_block_connector_battery/example/example_0003/README.md), [B12](../../../functional_block_connector_power/example/example_0001/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 3 × 2 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0053/README.md), [B9](../../../functional_block_connector_header/example/example_0056/README.md), [B10](../../../functional_block_connector_header/example/example_0054/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP6 · 2 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0055/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN1 · USB | [B13](../../../functional_block_connector_usb/example/example_0005/README.md) |
<!-- pattern-examples:end -->
