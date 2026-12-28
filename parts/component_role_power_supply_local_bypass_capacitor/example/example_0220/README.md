<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0220 · 3c01c2

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B66](../../../functional_block_communication_cellular/example/example_0005/README.md) |
| C15 | 68pF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B66](../../../functional_block_communication_cellular/example/example_0005/README.md) |
| C16 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B66](../../../functional_block_communication_cellular/example/example_0005/README.md) |
| C24 | 15pF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B66](../../../functional_block_communication_cellular/example/example_0005/README.md) |
| C25 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B68](../../../functional_block_communication_usb_uart_ch340/example/example_0015/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B67](../../../functional_block_communication_usb_uart_ch340/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
