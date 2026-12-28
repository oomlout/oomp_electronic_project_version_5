<!-- atlas-category:start -->
# SWD · Spark Fun STM32 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0055 · 6411bb

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J6 | CORTEX_DEBUG | 2 → SWDIO, 4 → SWCLK | Signal names on the same connector | [B25](../../../functional_block_connector_header_swd/example/example_0021/README.md) |
| U4 | STM32F405RGT6 | 46 → SWDIO, 49 → SWCLK | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Spark Fun STM32 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
