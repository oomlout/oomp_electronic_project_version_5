<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit FONA 800 GSM Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0636 · ae0c58

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 10pF | 1 → VBAT, 2 → GND | Inferred association with U1 at VBAT on VBAT | [B1](../../../functional_block_communication_cellular_sim800/example/example_0002/README.md) |
| C1 | 10µF | 1 → +5V, 2 → GND | Inferred association with U2 at VDD on +5V | [B22](../../../functional_block_battery_charger/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
