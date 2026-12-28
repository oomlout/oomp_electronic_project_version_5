<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun STM32 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0365 · 6411bb

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDDA on 3.3V | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md) |
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDDA on 3.3V | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md) |
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD2 on 3.3V | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD4 on 3.3V | [B9](../../../functional_block_controller_microcontroller_stm32f405rgt6/example/example_0001/README.md) |
| C20 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDD on 3.3V | [B28](../../../functional_block_memory_flash/example/example_0063/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
