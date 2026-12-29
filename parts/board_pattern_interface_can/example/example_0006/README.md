<!-- pattern-examples:start -->
# CANdiy-FD-Shield_v11 · example_0006

[board_pattern_interface_can](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12)

[<img src="../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="809c12 modules">](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md#inside-the-board)

Source · watterott · 809c12 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [UNO and test pads](../../../../navigation/functional_block/connector/arduino_shield/README.md) | U1 · UNO_ISP | [B1](../../../functional_block_connector_arduino_shield/example/example_0021/README.md) |
| [MCP2517FD controller](../../../../navigation/functional_block/communication/can_bus/README.md) | IC1 · MCP2517FDT-H/SL<br>Local bypass C3 · Local bypass C4 | [B2](../../../functional_block_communication_can_bus/example/example_0004/README.md) |
| [MCP2562FD bus driver](../../../../navigation/functional_block/communication/can_bus/README.md) | IC3 · MCP2562FDT-E/SN<br>Local bypass C1 · Local bypass C2 | [B3](../../../functional_block_communication_can_bus/example/example_0005/README.md) |
| [Two CAN sockets](../../../../navigation/functional_block/connector/rj45/README.md) | CAN1 · RJ45-6L-B | [B4](../../../functional_block_connector_rj45/example/example_0004/README.md) |
| [Power and GPIO LEDs](../../../../navigation/functional_block/indicator/status/README.md) | PWR0 · LEDCHIPLED_0603 | [B5](../../../functional_block_indicator_status/example/example_0444/README.md) |
<!-- pattern-examples:end -->
