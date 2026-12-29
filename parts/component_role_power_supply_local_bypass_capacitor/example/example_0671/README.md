<!-- atlas-category:start -->
# Local bypass capacitor · Little Wire ISP

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0671 · b6d224

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_little_wire_isp_little_wire_isp_current/README.md) · [Board pattern](../../../board_pattern_programming_avr/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_little_wire_isp_little_wire_isp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 100n | 1 → GND, 2 → 5.0V | Recorded association with U1 at VCC on 5.0V | [B4](../../../functional_block_controller_microcontroller_attiny45/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
