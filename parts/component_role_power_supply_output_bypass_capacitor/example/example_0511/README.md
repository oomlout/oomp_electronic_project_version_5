<!-- atlas-category:start -->
# Output bypass capacitor · Serial Basic CH340C

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0511 · d44969

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0003/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
