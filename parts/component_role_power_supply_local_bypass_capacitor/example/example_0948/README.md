<!-- atlas-category:start -->
# Local bypass capacitor · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0948 · b15559

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCCIO on +3V3 | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| C3 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCCIO on +3V3 | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| C4 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCCIO on +3V3 | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| C18 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC4 at VCC on +3V3 | [B8](../../../functional_block_security_authentication/example/example_0010/README.md) |
| C23 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC5 at VCCIO on +3V3 | [B10](../../../functional_block_radio_wifi/example/example_0004/README.md) |
| C24 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC5 at VCCIO on +3V3 | [B10](../../../functional_block_radio_wifi/example/example_0004/README.md) |
| C25 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC5 at VBAT on +3V3 | [B10](../../../functional_block_radio_wifi/example/example_0004/README.md) |
| C26 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC6 at VCC on +3V3 | [B11](../../../functional_block_radio_lora/example/example_0001/README.md) |
| C27 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC6 at VCC on +3V3 | [B11](../../../functional_block_radio_lora/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
