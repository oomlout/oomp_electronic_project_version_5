<!-- atlas-category:start -->
# Local bypass capacitor · sparkfun nrf52832 breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0878 · f552a2

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B6](../../../functional_block_controller_microcontroller_nrf52832/example/example_0001/README.md) |
| C16 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B6](../../../functional_block_controller_microcontroller_nrf52832/example/example_0001/README.md) |
| C17 | 4.7uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B6](../../../functional_block_controller_microcontroller_nrf52832/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
