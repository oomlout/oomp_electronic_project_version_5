<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Digi XBee Explorer USB C

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0315 · 565d7b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VCC on 3.3V | [B10](../../../functional_block_communication_usb_uart_ft231/example/example_0005/README.md) |
| C12 | 4.7uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VCC on 3.3V | [B10](../../../functional_block_communication_usb_uart_ft231/example/example_0005/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VCCIO on 3.3V | [B10](../../../functional_block_communication_usb_uart_ft231/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
