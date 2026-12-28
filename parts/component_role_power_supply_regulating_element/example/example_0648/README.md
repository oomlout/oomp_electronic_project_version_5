<!-- atlas-category:start -->
# Regulating element · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0648 · caf987

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/README.md) · [Board pattern](../../../board_pattern_display_controller_dvi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | NCP115ASN330 | 1 → VBUS, 2 → GND, 3 → VBUS, 5 → +3V3 | Primary device in power supply/linear regulator/ncp115 | [B7](../../../functional_block_power_supply_linear_regulator_ncp115/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
