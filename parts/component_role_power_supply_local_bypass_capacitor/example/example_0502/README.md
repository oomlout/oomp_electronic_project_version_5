<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Feather 32u4 FONA

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0502 · 8b2f51

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C9 | 10uF | 1 → +3V3, 2 → GND | Recorded association with IC1 at AVCC on +3V3 | [B6](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0006/README.md) |
| C2 | 33pF | 1 → VBAT, 2 → GND | Inferred association with U1 at VBAT on VBAT | [B22](../../../functional_block_communication_cellular_sim800/example/example_0001/README.md) |
| C5 | 10pF | 1 → VBAT, 2 → GND | Inferred association with U1 at VBAT on VBAT | [B22](../../../functional_block_communication_cellular_sim800/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
