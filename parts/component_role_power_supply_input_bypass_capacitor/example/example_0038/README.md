<!-- atlas-category:start -->
# Input bypass capacitor · Minimal P4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0038 · 12377b

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 4.7uF | 1 → +3.3V, 2 → GND | Inferred association with U1 at VIN on +3.3V | [B25](../../../functional_block_power_supply_switching_converter/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
