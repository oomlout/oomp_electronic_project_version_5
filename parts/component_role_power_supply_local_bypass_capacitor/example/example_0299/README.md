<!-- atlas-category:start -->
# Local bypass capacitor · OpenLog

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0299 · 51fca1

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_open_log_openlog_current/README.md) · [Board pattern](../../../board_pattern_data_logger_serial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_openlog_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U1 at AVCC on 3.3V | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
