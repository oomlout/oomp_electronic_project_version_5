<!-- atlas-category:start -->
# Regulating element · USB C Host Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0563 · b037fb

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_host/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | LM1117 | 1 → Net-(U2-ADJ), 2 → Net-(C2-Pad1), 3 → VIN, 4 → Net-(C2-Pad1) | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0101/README.md) |
| U6 | 3.3V/150mA | 1 → VDD, 2 → GND, 3 → VDD, 5 → 3.3V | Primary device in power supply/linear regulator/mic520533 | [B4](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0010/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
