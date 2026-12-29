<!-- pattern-examples:start -->
# Dual RS-232 adapter 1 REV0 · example_0005

[board_pattern_interface_rs232](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17)

[<img src="../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/presentation/module_square.svg" width="540" alt="280b17 modules">](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/README.md#inside-the-board)

Source · dangerous · 280b17 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [UART headers](../../../../navigation/functional_block/connector/header/power_data/README.md) | J3 · 10 pads · 2.54 mm | [B1](../../../functional_block_connector_header_power_data/example/example_0001/README.md) |
| [DTE transceiver](../../../../navigation/functional_block/communication/rs232/max3232/README.md) | U1 · MAX3232<br>Local bypass C1 | [B2](../../../functional_block_communication_rs232_max3232/example/example_0001/README.md) |
| [DCE transceiver](../../../../navigation/functional_block/communication/rs232/max3232/README.md) | U2 · MAX3232<br>Local bypass C7 | [B3](../../../functional_block_communication_rs232_max3232/example/example_0001/README.md) |
| [DE9 plug](../../../../navigation/functional_block/connector/serial/de9/README.md) | J1 · COM1 | [B4](../../../functional_block_connector_serial_de9/example/example_0001/README.md) |
| [DE9 socket](../../../../navigation/functional_block/connector/serial/de9/README.md) | J2 · COM2 | [B5](../../../functional_block_connector_serial_de9/example/example_0002/README.md) |
| [Power indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · LED | [B6](../../../functional_block_indicator_status_power/example/example_0378/README.md) |
<!-- pattern-examples:end -->
