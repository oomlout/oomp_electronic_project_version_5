<!-- pattern-examples:start -->
# Li Po Charger Booster5 V1 A · example_0001

[board_pattern_battery_charger_boost](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d)

[<img src="../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4dc58d modules">](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/README.md#inside-the-board)

Source · sparkfun · 4dc58d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831<br>Local bypass C10 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0046/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) | U2 · PAM2401<br>Input bypass C3 · Output bypass C1 · Output bypass C2 | [B2](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0001/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R4 · 750K | [B3](../../../functional_block_power_supply_feedback_divider/example/example_0011/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | D4 · BLUE | [B4](../../../functional_block_indicator_status_charge/example/example_0017/README.md) |
| [Shunt diode](../../../../navigation/functional_block/protection/shunt_diode/README.md) | D1 · 3A/40V/500mV | [B5](../../../functional_block_protection_shunt_diode/example/example_0001/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0212/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | RPROG0 · 2.0k | [B7](../../../functional_block_battery_charge_program/example/example_0023/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · DNP | [B8](../../../functional_block_configuration_resistor_network/example/example_0352/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 · 2 pads · 2 mm | [B9](../../../functional_block_connector_battery/example/example_0051/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J6 · 1 pads | [B10](../../../functional_block_connector_header/example/example_1812/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 3 × 2 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_1813/README.md), [B12](../../../functional_block_connector_header/example/example_1814/README.md), [B13](../../../functional_block_connector_header/example/example_1815/README.md) |
| [Header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J7 · 2 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1816/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · AMP FCI 10103594-0001LF | [B15](../../../functional_block_connector_usb/example/example_0249/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R2 · 750K | [B16](../../../functional_block_power_supply_enable/example/example_0022/README.md) |
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | S2 · SWITCH-DPDT-SMD-AYZ0202 | [B17](../../../functional_block_power_supply_load_switch/example/example_0018/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3 | [B18](../../../functional_block_test_contact/example/example_0718/README.md) |
<!-- pattern-examples:end -->
