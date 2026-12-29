<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Crickit for Circuit Playground

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0642 · af2ccb

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VDDIO on VDD | [B6](../../../functional_block_controller_microcontroller_atsamd21gqfn/example/example_0002/README.md) |
| C19 | 10uF | 1 → VDD, 2 → GND | Recorded association with IC1 at VDDIO on VDD | [B6](../../../functional_block_controller_microcontroller_atsamd21gqfn/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
