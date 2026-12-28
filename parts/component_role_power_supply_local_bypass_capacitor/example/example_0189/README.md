<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic Alphanumeric Display

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0189 · 32cc1e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 4.7uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VBAT on 3.3V | [B1](../../../functional_block_power_supply_switching_converter_boost/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
