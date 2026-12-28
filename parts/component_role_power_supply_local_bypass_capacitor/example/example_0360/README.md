<!-- atlas-category:start -->
# Local bypass capacitor · Red Board Turbo

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0360 · 639bac

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |
| C13 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VCC on 3.3V | [B32](../../../functional_block_memory_flash/example/example_0060/README.md) |
| C2 | 4.7uF | 1 → VBAT, 2 → GND | Inferred association with U1 at VBAT on VBAT | [B22](../../../functional_block_battery_charger/example/example_0041/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
