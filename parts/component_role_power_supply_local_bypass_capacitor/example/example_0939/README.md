<!-- atlas-category:start -->
# Local bypass capacitor · LoRa-Bee_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0939 · 44a427

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/README.md) · [Board pattern](../../../board_pattern_radio_lora/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCC on +3V3 | [B1](../../../functional_block_radio_transceiver/example/example_0004/README.md) |
| C2 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCC on +3V3 | [B1](../../../functional_block_radio_transceiver/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
