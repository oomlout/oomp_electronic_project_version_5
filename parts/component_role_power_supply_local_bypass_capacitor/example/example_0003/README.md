<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0003 · 01de2e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C21 | 0.1uF | 1 → 3.3V_SW, 2 → GND | Inferred association with U7 at VDD on 3.3V_SW | [B121](../../../functional_block_communication_ethernet/example/example_0004/README.md) |
| C32 | 10uF | 1 → 3.3V_SW, 2 → GND | Inferred association with U7 at VDD on 3.3V_SW | [B121](../../../functional_block_communication_ethernet/example/example_0004/README.md) |
| C4 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B126](../../../functional_block_communication_usb_uart_ch340/example/example_0005/README.md) |
| C26 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U9 at VCC on 3.3V | [B116](../../../functional_block_analog_switch/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
