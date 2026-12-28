<!-- atlas-category:start -->
# Regulating element · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0320 · 683280

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 3.3V | 1 → Net-(S2-P), 2 → GND, 3 → Net-(S2-P), 5 → VCC | Primary device in power supply/linear regulator | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0076/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
