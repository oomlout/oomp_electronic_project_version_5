<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Cypress USBUART BOB

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0441 · c0bf4b

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at IN on 5V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0133/README.md) |
| C4 | 4.7uF | 1 → 5V, 2 → GND | Recorded association with U2 at IN on 5V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0133/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
