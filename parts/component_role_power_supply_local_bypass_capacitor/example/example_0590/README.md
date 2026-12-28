<!-- atlas-category:start -->
# Local bypass capacitor · L86-M33 GNSS easyC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0590 · a40f06

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/README.md) · [Board pattern](../../../board_pattern_gnss_receiver_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10u | 1 → GND, 2 → 3V3 | Inferred association with U5 at VDD on 3V3 | [B7](../../../functional_block_controller_microcontroller_attiny1604/example/example_0001/README.md) |
| C5 | 100n | 1 → 3V3, 2 → GND | Recorded association with U5 at VDD on 3V3 | [B7](../../../functional_block_controller_microcontroller_attiny1604/example/example_0001/README.md) |
| C2 | 100n | 1 → GND, 2 → 3V3 | Inferred association with U2 at VCC on 3V3 | [B10](../../../functional_block_communication_gnss_l86/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
