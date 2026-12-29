<!-- pattern-examples:start -->
# Adafruit n RF52840 Bluefruit Feather Express · example_0005

[board_pattern_mcu_nrf52](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43785)

[<img src="../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e43785 modules">](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/README.md#inside-the-board)

Source · adafruit · e43785 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52840_bluefruit_feather_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C9 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0031/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0739/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · 32.768 KHz | [B2](../../../functional_block_clock_crystal/example/example_0058/README.md) |
| [Source selection](../../../../navigation/functional_block/power_supply/source_selection/README.md) | Q3 · AO3401 | [B3](../../../functional_block_power_supply_source_selection/example/example_0003/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R12 · 100K Pack | [B4](../../../functional_block_configuration_resistor_network/example/example_0278/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · ORANGE + 1 more | [B5](../../../functional_block_indicator_activity/example/example_0310/README.md), [B6](../../../functional_block_indicator_activity/example/example_0311/README.md), [B7](../../../functional_block_indicator_activity/example/example_0312/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/mdbt50/README.md) | MDBT1 · MDBT50 | [B8](../../../functional_block_controller_module_mdbt50/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Output bypass C3 · Output bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0007/README.md) |
| [Reference filter](../../../../navigation/functional_block/analog/reference_filter/README.md) | C10 · 0.1uF | [B10](../../../functional_block_analog_reference_filter/example/example_0003/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/series_resistor/README.md) | 2 × 22 ohm | [B11](../../../functional_block_communication_usb_series_resistor/example/example_0011/README.md), [B12](../../../functional_block_communication_usb_series_resistor/example/example_0012/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X3 · 2 pads · 2 mm | [B13](../../../functional_block_connector_battery/example/example_0014/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | MS1 · 30 pads | [B14](../../../functional_block_connector_header/example/example_1145/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · MicroUSB | [B15](../../../functional_block_connector_usb/example/example_0156/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B_3535FULL | [B16](../../../functional_block_indicator_addressable_led/example/example_0081/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW2 · RKB2 | [B17](../../../functional_block_input_switch/example/example_0382/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | IC2 · GD25Q16 | [B18](../../../functional_block_memory_flash/example/example_0030/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B19](../../../functional_block_power_supply_bypass/example/example_0633/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0748/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10uF | [B20](../../../functional_block_power_supply_bypass/example/example_0737/README.md) |
| [VHI rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 10uF | [B21](../../../functional_block_power_supply_bypass/example/example_0738/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · DNP | [B24](../../../functional_block_power_supply_inductor/example/example_0022/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | X2 · 2x5 0.05" | [B25](../../../functional_block_programming_debug_port/example/example_0014/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · RKB2 | [B26](../../../functional_block_programming_reset/example/example_0084/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TPTP10R · 2 × TPTP12R | [B27](../../../functional_block_test_contact/example/example_0405/README.md), [B28](../../../functional_block_test_contact/example/example_0407/README.md), [B29](../../../functional_block_test_contact/example/example_0399/README.md), [B30](../../../functional_block_test_contact/example/example_0400/README.md), [B31](../../../functional_block_test_contact/example/example_0401/README.md) |
<!-- pattern-examples:end -->
