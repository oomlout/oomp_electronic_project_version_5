<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit FONA 800 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0611 · a8b1af

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10µF | 1 → +5V, 2 → GND | Inferred association with U2 at VDD on +5V | [B1](../../../functional_block_battery_charger/example/example_0019/README.md) |
| C7 | 100uF | 1 → VBAT, 2 → GND | Inferred association with U2 at VBAT on VBAT | [B1](../../../functional_block_battery_charger/example/example_0019/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
