<!-- atlas-category:start -->
# Input bypass capacitor · FTDI Smart Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0154 · 40d394

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md) · [Board pattern](../../../board_pattern_usb_uart_multiplexer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → 5V, C → GND | Recorded association with U2 at IN on 5V | [B5](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0004/README.md) |
| C2 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at IN on 5V | [B5](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0004/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
