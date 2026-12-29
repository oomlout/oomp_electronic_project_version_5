<!-- pattern-examples:start -->
# pt1 · example_0003

[board_pattern_interface_usb_hub](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_electrolama_pt1_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fad230)

[<img src="../../../oomp_project_github_electrolama_pt1_current/oomp_normalized/presentation/module_square.svg" width="540" alt="fad230 modules">](../../../oomp_project_github_electrolama_pt1_current/README.md#inside-the-board)

Source · electrolama · fad230 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_electrolama_pt1_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Enable](../../../../navigation/functional_block/logic/enable/README.md) | IC3 · SN74LVC1G57DBV<br>Local bypass C6 (inferred) | [B1](../../../functional_block_logic_enable/example/example_0001/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0867/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Green | [B2](../../../functional_block_indicator_status_power/example/example_0140/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10u · 100n | [B3](../../../functional_block_analog_capacitor/example/example_0694/README.md), [B4](../../../functional_block_analog_capacitor/example/example_0695/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0696/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5k1 | [B6](../../../functional_block_analog_rail_bias/example/example_0749/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0750/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R6 · 100k | [B8](../../../functional_block_analog_resistor/example/example_0405/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | XT1 · 12MHz | [B9](../../../functional_block_clock_crystal/example/example_0072/README.md) |
| [Usb hub](../../../../navigation/functional_block/communication/usb_hub/sl2_1a/README.md) | IC2 · SL2.1A<br>Local bypass C10 (inferred) | [B10](../../../functional_block_communication_usb_hub_sl2_1a/example/example_0001/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0867/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch343/README.md) | IC1 · CH343P | [B11](../../../functional_block_communication_usb_uart_ch343/example/example_0005/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SJ2W | [B12](../../../functional_block_configuration_strap/example/example_0409/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J1 · 6 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1288/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | 2 × USB-C · USB-A Female | [B14](../../../functional_block_connector_usb/example/example_0172/README.md), [B15](../../../functional_block_connector_usb/example/example_0173/README.md), [B16](../../../functional_block_connector_usb/example/example_0174/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 47u · 100n + 1 more | [B18](../../../functional_block_power_supply_bypass/example/example_0867/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0870/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0871/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0871/README.md) |
| [VUSB_SW_OUT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 47u · 100n | [B20](../../../functional_block_power_supply_bypass/example/example_0868/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0872/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0872/README.md) |
| [/VUSB_IN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10n | [B21](../../../functional_block_power_supply_bypass/example/example_0869/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | L1 · FB, 2A | [B27](../../../functional_block_power_supply_ferrite/example/example_0118/README.md) |
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | IC4 · RT9742CGJ5 | [B28](../../../functional_block_power_supply_load_switch/example/example_0015/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × SRV05-4-P-T7 | [B29](../../../functional_block_protection_transient_suppression/example/example_0009/README.md), [B30](../../../functional_block_protection_transient_suppression/example/example_0010/README.md) |
<!-- pattern-examples:end -->
