<!-- pattern-examples:start -->
# Adafruit bq25185 with 3.3 V Output · example_0021

[board_pattern_power_battery_charger](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b8a20)

[<img src="../../../oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/oomp_normalized/presentation/module_square.svg" width="540" alt="9b8a20 modules">](../../../oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/README.md#inside-the-board)

Source · adafruit · 9b8a20 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/bq25185/README.md) | IC2 · BQ25185<br>Local bypass C8 | [B1](../../../functional_block_battery_charger_bq25185/example/example_0003/README.md) |
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D1 · NSR0320 | [B2](../../../functional_block_power_supply_diode_or/example/example_0012/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | R20 · 600 | [B3](../../../functional_block_battery_charge_program/example/example_0011/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/buck/README.md) | IC1 · TLV62569<br>Input bypass C4 | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0001/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R8 · 453K | [B5](../../../functional_block_power_supply_feedback_divider/example/example_0004/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | ORANGE · RED | [B6](../../../functional_block_indicator_status_charge/example/example_0008/README.md), [B7](../../../functional_block_indicator_status_charge/example/example_0009/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED3 · GREEN | [B8](../../../functional_block_indicator_status_power/example/example_0076/README.md) |
| [Temperature sense](../../../../navigation/functional_block/battery/temperature_sense/README.md) | R16 · 10K | [B9](../../../functional_block_battery_temperature_sense/example/example_0005/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/cc_pulldown/README.md) | 2 × 5.1K | [B10](../../../functional_block_communication_usb_cc_pulldown/example/example_0008/README.md), [B11](../../../functional_block_communication_usb_cc_pulldown/example/example_0009/README.md) |
| [Voltage select](../../../../navigation/functional_block/configuration/voltage_select/README.md) | R19 · 13K | [B12](../../../functional_block_configuration_voltage_select/example/example_0003/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | VBAT0 · 2 pads · 2 mm | [B13](../../../functional_block_connector_battery/example/example_0022/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0749/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | JP2 · 2.5mm_1x3 | [B15](../../../functional_block_connector_terminal/example/example_0085/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · USB C | [B16](../../../functional_block_connector_usb/example/example_0108/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R7 · 100K | [B17](../../../functional_block_power_supply_enable/example/example_0009/README.md) |
<!-- pattern-examples:end -->
