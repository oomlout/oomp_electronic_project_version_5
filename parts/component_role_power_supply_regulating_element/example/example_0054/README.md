<!-- atlas-category:start -->
# Regulating element · Minimal P4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0054 · 12377b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TLV62569DBV | 1 → /EN_DCDC, 2 → GND, 3 → Net-(U1-SW), 4 → +3.3V, 5 → /FB_DCDC | Primary device in power supply/switching converter | [B25](../../../functional_block_power_supply_switching_converter/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
