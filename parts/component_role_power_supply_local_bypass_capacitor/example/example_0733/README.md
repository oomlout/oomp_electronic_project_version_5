<!-- atlas-category:start -->
# Local bypass capacitor · Variable Load

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0733 · c92542

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_variable_load_variable_load_current/README.md) · [Board pattern](../../../board_pattern_power_electronic_load/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_variable_load_variable_load_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1.0uF | 1 → 5V, 2 → GND | Inferred association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |
| C3 | 1.0uF | 1 → 5V, 2 → GND | Recorded association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |
| C4 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |
| C6 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |
| C8 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |
| C9 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U1 at VDDA on 5V | [B3](../../../functional_block_controller_microcontroller_psoc/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
