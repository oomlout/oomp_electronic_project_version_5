<!-- atlas-category:start -->
# UART · Serial Controlled Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0400 · c0ff5d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | DNP | 1 → RX_SCL_MOSI_IN, 2 → TX_SDA_MISO_IN | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_2620/README.md) |
| U1 | CY8C4245LQI-483 | 26 → RX_SCL_MOSI_IN, 27 → TX_SDA_MISO_IN | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_cy8c4245/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Serial Controlled Motor Driver](summary.svg)](summary.svg)
<!-- atlas-category:end -->
