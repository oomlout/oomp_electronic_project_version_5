<!-- atlas-category:start -->
# SWD · Spark Fun Wireless Joy Stick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0071 · 7c9cc0

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CORTEX_DEBUGPTH | 2 → SWDIO, 4 → SWCLK | Signal names on the same connector | [B21](../../../functional_block_connector_header_swd/example/example_0024/README.md) |
| U8 | ATSAMD21G-A | 45 → SWCLK, 46 → SWDIO | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Spark Fun Wireless Joy Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
