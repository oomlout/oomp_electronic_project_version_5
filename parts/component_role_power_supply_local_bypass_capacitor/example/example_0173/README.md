<!-- atlas-category:start -->
# Local bypass capacitor · esp8266 ir blaster

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0173 · 2e3b1e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/README.md) · [Board pattern](../../../board_pattern_remote_control_infrared/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VCC on 3.3V | [B5](../../../functional_block_controller_microcontroller/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
