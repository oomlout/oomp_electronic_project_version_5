<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Bluefruit LE Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0259 · 47254b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1uF | 1 → +3V3, 2 → GND | Inferred association with U1 at AVDD on +3V3 | [B11](../../../functional_block_communication_radio_bluetooth/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
