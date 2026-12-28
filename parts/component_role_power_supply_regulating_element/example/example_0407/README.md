<!-- atlas-category:start -->
# Regulating element · Console Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0407 · 82a277

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_edison_console_block_console_block_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_console_block_console_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | TPS62065 | 1 → GND, 2 → Net-(L1-1), 3 → GND, 4 → Net-(U4-FB), 5 → 5V, 6 → GND, 7 → 5V, 8 → 5V, PAD → GND | Primary device in power supply/switching converter/buck/tps62065 | [B1](../../../functional_block_power_supply_switching_converter_buck_tps62065/example/example_0004/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
