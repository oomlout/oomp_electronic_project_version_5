<!-- pattern-examples:start -->
# Adafruit n RF52 Bluefruit Feather · example_0003

[board_pattern_mcu_nrf52](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a1676)

[<img src="../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7a1676 modules">](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/README.md#inside-the-board)

Source · adafruit · 7a1676 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C5 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0014/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · ORANGE + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0168/README.md), [B3](../../../functional_block_indicator_activity/example/example_0160/README.md), [B4](../../../functional_block_indicator_activity/example/example_0169/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/mdbt42/README.md) | U1 · MDBT42<br>Local bypass C3 (inferred) | [B5](../../../functional_block_controller_module_mdbt42/example/example_0001/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112(3.3V)<br>Input bypass C6 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0023/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 22pF · 2 × 300pF + 4 more | [B7](../../../functional_block_analog_capacitor/example/example_0243/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0249/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0250/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0244/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0245/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0246/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0247/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0248/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 1N4148 · MBR120 | [B15](../../../functional_block_analog_diode/example/example_0131/README.md), [B16](../../../functional_block_analog_diode/example/example_0132/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100K · 100k + 2 more | [B17](../../../functional_block_analog_rail_bias/example/example_0334/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0335/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0336/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0337/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R9 · 1K | [B21](../../../functional_block_analog_resistor/example/example_0187/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3415U-7 | [B22](../../../functional_block_analog_transistor/example/example_0033/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | X4 · 32.768 | [B23](../../../functional_block_clock_crystal/example/example_0034/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2104/README.md) | U4 · CP2104 | [B24](../../../functional_block_communication_usb_uart_cp2104/example/example_0005/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ2 · BAT | [B25](../../../functional_block_configuration_strap/example/example_0176/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | 2 × 1 pads · 30 pads | [B26](../../../functional_block_connector_feather/example/example_0009/README.md), [B28](../../../functional_block_connector_header/example/example_0605/README.md), [B29](../../../functional_block_connector_header/example/example_0606/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X1 · 2 × 5 · 1.27 mm | [B27](../../../functional_block_connector_header/example/example_0604/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X2 · 2 pads · 2 mm | [B30](../../../functional_block_connector_jst/example/example_0031/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · 4u20329 | [B31](../../../functional_block_connector_usb/example/example_0084/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B32](../../../functional_block_input_switch/example/example_0350/README.md), [B33](../../../functional_block_input_switch/example/example_0188/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10µF | [B34](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0265/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L2 · 10uH | [B38](../../../functional_block_power_supply_inductor/example/example_0015/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R7 · 10K | [B39](../../../functional_block_programming_reset_bias/example/example_0048/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TESTPOINTROUND2MM · FRST | [B40](../../../functional_block_test_contact/example/example_0237/README.md), [B41](../../../functional_block_test_contact/example/example_0002/README.md), [B42](../../../functional_block_test_contact/example/example_0001/README.md) |
<!-- pattern-examples:end -->
