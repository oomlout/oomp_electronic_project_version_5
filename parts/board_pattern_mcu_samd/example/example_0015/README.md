<!-- pattern-examples:start -->
# SAMD51 Thing Plus · example_0015

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8012a)

[<img src="../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a8012a modules">](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/README.md#inside-the-board)

Source · sparkfun · a8012a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0061/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0093/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0261/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B4](../../../functional_block_indicator_activity/example/example_0770/README.md), [B5](../../../functional_block_indicator_activity/example/example_0771/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd51j20aa/README.md) | U2 · ATSAMD51J20A-A | [B6](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3V<br>Input bypass C7 · Output bypass C10 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0124/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 15pF · 2 × 4.7uF + 2 more | [B8](../../../functional_block_analog_capacitor/example/example_1434/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1438/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1435/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1436/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1404/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1437/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B14](../../../functional_block_analog_diode/example/example_0352/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k | [B15](../../../functional_block_analog_rail_bias/example/example_1667/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1668/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0943/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V | [B18](../../../functional_block_analog_transistor/example/example_0165/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B19](../../../functional_block_clock_crystal/example/example_0177/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 16 pads · 2.54 mm · 12 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2477/README.md), [B21](../../../functional_block_connector_header_thing_plus/example/example_0006/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 · 2 pads · 2 mm | [B22](../../../functional_block_connector_jst/example/example_0114/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J6 · AMP FCI 10103594-0001LF | [B23](../../../functional_block_connector_usb/example/example_0314/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/spi/README.md) | U4 · 4Mb Flash | [B24](../../../functional_block_memory_flash_spi/example/example_0007/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 4.7uF | [B25](../../../functional_block_power_supply_bypass/example/example_1249/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1250/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B26](../../../functional_block_power_supply_bypass/example/example_1106/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1106/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · FB - 30Ohm | [B29](../../../functional_block_power_supply_inductor/example/example_0071/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B30](../../../functional_block_programming_reset/example/example_0182/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10k | [B31](../../../functional_block_programming_reset_bias/example/example_0144/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINTTP_15TH_THRU | [B32](../../../functional_block_test_contact/example/example_1049/README.md), [B33](../../../functional_block_test_contact/example/example_0888/README.md) |
<!-- pattern-examples:end -->
