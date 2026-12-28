<!-- atlas-category:start -->
# Local bypass capacitor · The Flying Jalapeno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0773 · d8718e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/README.md) · [Board pattern](../../../board_pattern_controller_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C22 | 0.1uF | 1 → GND, 2 → VCC | Inferred association with U1 at VCC on VCC | [B7](../../../functional_block_controller_microcontroller_atmega2560/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
