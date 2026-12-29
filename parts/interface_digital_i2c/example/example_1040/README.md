<!-- atlas-category:start -->
# I²C · mini-motor-controller

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1040 · 8e0110

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md) · [Board pattern](../../../board_pattern_drive_stepper/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 28.15 × 24.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | IN | 2 → SCL, 3 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_header/example/example_0014/README.md) |
| U2 | STM32F030F4Px | 17 → SCL, 18 → SDA | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on mini-motor-controller](summary.svg)](summary.svg)
<!-- atlas-category:end -->
