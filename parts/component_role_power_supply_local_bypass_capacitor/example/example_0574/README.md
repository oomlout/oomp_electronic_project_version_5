<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0574 · 9e3c8c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1.0uF | 1 → GND, 2 → VCC | Recorded association with U3 at VCC on VCC | [B9](../../../functional_block_controller_microcontroller_atmega32/example/example_0009/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → VCC | Recorded association with U3 at AVCC on VCC | [B9](../../../functional_block_controller_microcontroller_atmega32/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
