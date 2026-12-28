<!-- atlas-category:start -->
# Local bypass capacitor · esp32 thing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0545 · 968dca

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 100pF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |
| C20 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |
| C21 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |
| C22 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |
| C23 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |
| C25 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
