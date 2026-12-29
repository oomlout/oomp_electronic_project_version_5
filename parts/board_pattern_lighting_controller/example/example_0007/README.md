<!-- pattern-examples:start -->
# Lumi Drive · example_0007

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16af89)

[<img src="../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/presentation/module_square.svg" width="540" alt="16af89 modules">](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md#inside-the-board)

Source · sparkfun · 16af89 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Filter](../../../../navigation/functional_block/power_supply/filter/README.md) | FB1 · 30Ω/1.8A | [B1](../../../functional_block_power_supply_filter/example/example_0008/README.md) |
| [Source selection](../../../../navigation/functional_block/power_supply/source_selection/README.md) | Q1 · 2.5A/30V/105mΩ | [B2](../../../functional_block_power_supply_source_selection/example/example_0004/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831<br>Local bypass C1 (inferred) | [B3](../../../functional_block_battery_charger_mcp73831/example/example_0038/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0972/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B4](../../../functional_block_programming_reset/example/example_0114/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/cc_pulldown/README.md) | R6 · 5.1k | [B5](../../../functional_block_communication_usb_cc_pulldown/example/example_0013/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B6](../../../functional_block_clock_crystal/example/example_0088/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B7](../../../functional_block_indicator_activity/example/example_0400/README.md), [B8](../../../functional_block_indicator_activity/example/example_0401/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U2 · ATSAMD21G-A<br>Local bypass C12 (inferred) · Local bypass C4 | [B9](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0001/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C8 · Output bypass C10 · Output bypass C9 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0081/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · 1A/23V/620mV | [B11](../../../functional_block_analog_diode/example/example_0353/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R4 · 10k | [B12](../../../functional_block_analog_rail_bias/example/example_0943/README.md) |
| [Chip select](../../../../navigation/functional_block/configuration/chip_select/README.md) | R5 · 10k | [B13](../../../functional_block_configuration_chip_select/example/example_0021/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J6 · 2 pads · 2 mm | [B14](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J1 · 2 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1487/README.md) |
| [Header](../../../../navigation/functional_block/connector/header/README.md) | 2 × CONN_02SMALL_POKEHOME | [B16](../../../functional_block_connector_header/example/example_1488/README.md), [B17](../../../functional_block_connector_header/example/example_1489/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J5 · 6 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1490/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J8 · USB_C16PIN | [B19](../../../functional_block_connector_usb/example/example_0200/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BTN2 | [B20](../../../functional_block_input_switch/example/example_0460/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · W25Q32FV<br>Local bypass C14 (inferred) | [B21](../../../functional_block_memory_flash/example/example_0045/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [V_USB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 4.7uF | [B25](../../../functional_block_power_supply_bypass/example/example_0973/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TEST-POINT3X4 · TP-!RESET! + 4 more | [B26](../../../functional_block_test_contact/example/example_0568/README.md), [B27](../../../functional_block_test_contact/example/example_0569/README.md), [B28](../../../functional_block_test_contact/example/example_0570/README.md), [B29](../../../functional_block_test_contact/example/example_0571/README.md), [B30](../../../functional_block_test_contact/example/example_0572/README.md), [B31](../../../functional_block_test_contact/example/example_0573/README.md), [B32](../../../functional_block_test_contact/example/example_0574/README.md), [B33](../../../functional_block_test_contact/example/example_0575/README.md) |
<!-- pattern-examples:end -->
