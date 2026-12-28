<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Mega Pro Mini 3.3 V

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0290 · 4f49e0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC3 on 3.3V | [B5](../../../functional_block_controller_microcontroller_atmega2560/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC2 on 3.3V | [B5](../../../functional_block_controller_microcontroller_atmega2560/example/example_0001/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B5](../../../functional_block_controller_microcontroller_atmega2560/example/example_0001/README.md) |
| C9 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC1 on 3.3V | [B5](../../../functional_block_controller_microcontroller_atmega2560/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
