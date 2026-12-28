<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Airlift Bitsy Add On

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0856 · efe82f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_airlift_bitsy_add_on_pcb_adafruit_airlift_bitsy_add_on_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_airlift_bitsy_add_on_pcb_adafruit_airlift_bitsy_add_on_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U5 at VCCIO on 3.3V | [B3](../../../functional_block_communication_radio_nina_w102/example/example_0001/README.md) |
| C5 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with IC3 at VCC on 3.3V | [B10](../../../functional_block_logic_buffer/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
