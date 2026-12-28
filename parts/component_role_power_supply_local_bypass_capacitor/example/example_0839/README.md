<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0839 · eb0a75

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VCC on 3.3V | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0043/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U2 at AVCC on 3.3V | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0043/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
