<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Mini Gen

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0433 · 76a106

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/README.md) · [Board pattern](../../../board_pattern_analog_signal_generator/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → DGND, 2 → VCC | Inferred association with U4 at VDD on VCC | [B2](../../../functional_block_analog_amplifier/example/example_0027/README.md) |
| C8 | 0.1uF | 1 → VCC, 2 → DGND | Inferred association with U3 at VDD on VCC | [B1](../../../functional_block_analog_converter_ad9837/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
