<!-- atlas-category:start -->
# Local bypass capacitor · Lily Pad Simblee

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0002 · 00c071

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_simblee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 22uF | 1 → V_BATT, 2 → GND | Recorded association with U2 at VBAT on V_BATT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0035/README.md) |
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDD on 3.3V | [B10](../../../functional_block_communication_radio_rfd77101/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
