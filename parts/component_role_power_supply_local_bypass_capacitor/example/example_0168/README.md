<!-- atlas-category:start -->
# Local bypass capacitor · DS1307 Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0168 · 2ca178

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_ds1307_breakout_board_ds1307_rev_b_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ds1307_breakout_board_ds1307_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B2](../../../functional_block_clock_realtime_ds1307/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
