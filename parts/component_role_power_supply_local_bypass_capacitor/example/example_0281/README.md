<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Feather M0 Adalogger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0281 · 4da17b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10µF | 1 → VBAT, 2 → GND | Recorded association with U3 at VBAT on VBAT | [B3](../../../functional_block_battery_charger/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
