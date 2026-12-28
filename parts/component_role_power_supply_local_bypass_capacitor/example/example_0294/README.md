<!-- atlas-category:start -->
# Local bypass capacitor · Geiger Counter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0294 · 510018

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/README.md) · [Board pattern](../../../board_pattern_radiation_counter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | A → 5V, C → GND | Inferred association with U10 at VCC on 5V | [B10](../../../functional_block_communication_usb_uart_ft232/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
