<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit DC Power BFF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0556 · f5aa88

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/README.md) · [Board pattern](../../../board_pattern_power_converter_buck/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF/25V | 1 → 12V, 2 → GND | Recorded association with IC1 at IN on 12V | [B1](../../../functional_block_power_supply_switching_converter_buck_mpm3610/example/example_0002/README.md) |
| C2 | 1uF/25V | 1 → 12V, 2 → GND | Recorded association with IC1 at IN on 12V | [B1](../../../functional_block_power_supply_switching_converter_buck_mpm3610/example/example_0002/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
