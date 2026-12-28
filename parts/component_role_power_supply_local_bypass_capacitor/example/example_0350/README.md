<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Gainer PSo C Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0350 · 5fa4ef

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U2 at VCC on 5V | [B8](../../../functional_block_communication_usb_uart_ft232/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
