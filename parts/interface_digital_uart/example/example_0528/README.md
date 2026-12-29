<!-- atlas-category:start -->
# UART · ADXL362 Wake On Shake

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0528 · fd0a22

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 24.13 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI_DEVICE | P$2 → TXO, P$3 → RXI | Signal names on the same connector | [B10](../../../functional_block_connector_uart/example/example_0042/README.md) |
| U2 | ATTINY2313A | 2 → RXI, 3 → TXO, 6 → RXI | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_attiny2313/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ADXL362 Wake On Shake](summary.svg)](summary.svg)
<!-- atlas-category:end -->
