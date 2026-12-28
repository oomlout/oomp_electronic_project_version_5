<!-- atlas-category:start -->
# Output bypass capacitor · FTDI Smart Basic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0159 · 40d394

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md) · [Board pattern](../../../board_pattern_usb_uart_multiplexer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | A → 3.3V, C → GND | Recorded association with U2 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0004/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0004/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
