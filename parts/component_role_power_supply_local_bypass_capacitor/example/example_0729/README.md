<!-- atlas-category:start -->
# Local bypass capacitor · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0729 · c84430

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at DVDD on 3.3V | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |
| C19 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at DVDD on 3.3V | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |
| C20 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at DVDD on 3.3V | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |
| C21 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at DVDD on 3.3V | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |
| C6 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at DVDD on 3.3V | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B9](../../../functional_block_controller_module_mgm240p/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B52](../../../functional_block_memory_eeprom/example/example_0013/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VCC on 3.3V | [B53](../../../functional_block_memory_flash/example/example_0061/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
