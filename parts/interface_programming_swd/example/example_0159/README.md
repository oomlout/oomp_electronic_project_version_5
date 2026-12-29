<!-- atlas-category:start -->
# SWD · mini-motor-controller

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0159 · 8e0110

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md) · [Board pattern](../../../board_pattern_drive_stepper/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 28.15 × 24.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| P1 | TC2030 | 2 → SWDIO, 4 → SWCLK | Signal names on the same device | [B7](../../../functional_block_programming_debugger/example/example_0009/README.md) |
| U2 | STM32F030F4Px | 19 → SWDIO, 20 → SWCLK | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on mini-motor-controller](summary.svg)](summary.svg)
<!-- atlas-category:end -->
