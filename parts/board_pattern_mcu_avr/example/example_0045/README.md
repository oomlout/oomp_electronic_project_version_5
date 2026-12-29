<!-- pattern-examples:start -->
# Lily Pad USB Plus Standalone · example_0045

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3)

[<img src="../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a8c1f3 modules">](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md#inside-the-board)

Source · sparkfun · a8c1f3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0063/README.md) |
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | J1 · SEWTAP_LONG-2SIDE | [B2](../../../functional_block_connector_sew_tab/example/example_0044/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 6 × WHITE · GREEN + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0774/README.md), [B4](../../../functional_block_indicator_activity/example/example_0776/README.md), [B5](../../../functional_block_indicator_activity/example/example_0777/README.md), [B6](../../../functional_block_indicator_activity/example/example_0778/README.md), [B7](../../../functional_block_indicator_activity/example/example_0779/README.md), [B8](../../../functional_block_indicator_activity/example/example_0780/README.md), [B9](../../../functional_block_indicator_activity/example/example_0781/README.md), [B10](../../../functional_block_indicator_activity/example/example_0775/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) | U5 · 32U4<br>Local bypass C2 · Local bypass C3 · Local bypass C4 (inferred) · Local bypass C5 | [B11](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0012/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1255/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Output bypass C6 | [B12](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0125/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C8 · 4.7uF | [B13](../../../functional_block_analog_capacitor/example/example_1442/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 3A/40V/500mV | [B14](../../../functional_block_analog_diode/example/example_0507/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 22 · 330 | [B15](../../../functional_block_analog_resistor/example/example_1005/README.md), [B16](../../../functional_block_analog_resistor/example/example_1006/README.md), [B17](../../../functional_block_analog_resistor/example/example_1007/README.md), [B18](../../../functional_block_analog_resistor/example/example_1008/README.md), [B19](../../../functional_block_analog_resistor/example/example_1009/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 8MHz | [B20](../../../functional_block_clock_crystal/example/example_0161/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J16 · 2 pads · 2 mm | [B21](../../../functional_block_connector_jst/example/example_0114/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J15 · AMP FCI 10103594-0001LF | [B22](../../../functional_block_connector_usb/example/example_0316/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D10 · XZM2CRKM2DGFBB45SCCB | [B23](../../../functional_block_indicator_status/example/example_0409/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH-DPDT-SMD-AYZ0202 | [B24](../../../functional_block_input_switch/example/example_0636/README.md) |
| [VCC_1 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 4.7uF | [B26](../../../functional_block_power_supply_bypass/example/example_1256/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · !RESET | [B27](../../../functional_block_programming_reset/example/example_0183/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R3 · 10k | [B28](../../../functional_block_programming_reset_bias/example/example_0110/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 8 × TEST-POINT3 | [B29](../../../functional_block_test_contact/example/example_0726/README.md), [B30](../../../functional_block_test_contact/example/example_0727/README.md), [B31](../../../functional_block_test_contact/example/example_0728/README.md), [B32](../../../functional_block_test_contact/example/example_0889/README.md), [B33](../../../functional_block_test_contact/example/example_0696/README.md), [B34](../../../functional_block_test_contact/example/example_1117/README.md), [B35](../../../functional_block_test_contact/example/example_0890/README.md), [B36](../../../functional_block_test_contact/example/example_0891/README.md) |
<!-- pattern-examples:end -->
