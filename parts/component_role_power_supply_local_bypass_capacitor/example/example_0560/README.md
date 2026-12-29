<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Pi AVR Programmer HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0560 · 9abf7d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B25](../../../functional_block_input_touch/example/example_0013/README.md) |
| C7 | 0.1uF | 1 → VCC_T_SELECTED, 2 → GND | Inferred association with U2 at VCC on VCC_T_SELECTED | [B26](../../../functional_block_level_translation_integrated_74lvc4066/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
