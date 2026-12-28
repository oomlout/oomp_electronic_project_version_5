<!-- atlas-category:start -->
# Local bypass capacitor · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0475 · 82f4ff

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_fio_v3_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → VBATT, C → GND | Recorded association with U1 at VBAT on VBATT | [B2](../../../functional_block_battery_charger_mcp73831/example/example_0056/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
