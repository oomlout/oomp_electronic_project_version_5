<!-- atlas-category:start -->
# Local bypass capacitor · HX711 Load Cell

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0387 · 6af9ea

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/README.md) · [Board pattern](../../../board_pattern_sensor_load_cell/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 100nF | 1 → GND, 2 → VCC | Recorded association with U1 at DVDD on VCC | [B1](../../../functional_block_analog_converter_hx711/example/example_0003/README.md) |
| C6 | 10uF | 1 → GND, 2 → VCC | Recorded association with U1 at DVDD on VCC | [B1](../../../functional_block_analog_converter_hx711/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
