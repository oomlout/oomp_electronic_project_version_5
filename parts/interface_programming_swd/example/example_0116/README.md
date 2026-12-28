<!-- atlas-category:start -->
# SWD · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0116 · c6430b

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_03X2 | 2 → RA6_SWDIO/TMS, 3 → RA6_SWCLK/TCK | Signal names on the same connector | [B65](../../../functional_block_programming_debug_port/example/example_0050/README.md) |
| J5 | SWD-5PIN | 2 → DA14531_SWDIO, 3 → DA14531_SWCLK | Signal names on the same connector | [B66](../../../functional_block_programming_debug_port/example/example_0051/README.md) |
| U1 | R7FA6M5 | 50 → RA6_SWCLK/TCK, 51 → RA6_SWDIO/TMS | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_ra6m5/example/example_0001/README.md) |
| U2 | DA14531MOD | 9 → DA14531_SWDIO, 10 → DA14531_SWCLK | Signal names on the same device | [B36](../../../functional_block_communication_bluetooth/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on SparkFun Thing Plus - RA6M5](summary.svg)](summary.svg)
<!-- atlas-category:end -->
