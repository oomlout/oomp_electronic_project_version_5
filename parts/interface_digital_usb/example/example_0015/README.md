<!-- atlas-category:start -->
# USB data · Pi Servo p HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0015 · 0a0dcc

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/README.md) · [Board pattern](../../../board_pattern_driver_servo/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J20 | USB C | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0190/README.md) |
| U3 | CH340C | 5 → D+, 6 → D- | Signal names on the same device | [B39](../../../functional_block_communication_usb_uart_ch340/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Pi Servo p HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->
