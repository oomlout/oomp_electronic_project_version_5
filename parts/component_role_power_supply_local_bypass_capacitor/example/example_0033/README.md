<!-- atlas-category:start -->
# Local bypass capacitor · HX711 Load Cell easyC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0033 · 0b3ba5

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_interface_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 0.1uF | 1 → 3V3, 2 → GND | Recorded association with U2 at VDD on 3V3 | [B5](../../../functional_block_controller_microcontroller_avr_attiny404/example/example_0002/README.md) |
| C6 | 10uF | 1 → GND, 2 → 3V3 | Inferred association with U1 at DVDD on 3V3 | [B1](../../../functional_block_analog_converter_hx711/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
