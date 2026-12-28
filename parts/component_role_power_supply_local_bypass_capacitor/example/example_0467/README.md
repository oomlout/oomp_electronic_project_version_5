<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Micro View USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0467 · 7ffbf1

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 10uF | A → 5V, C → GND | Inferred association with U1 at VCC on 5V | [B7](../../../functional_block_communication_usb_uart_ft231/example/example_0008/README.md) |
| C5 | 0.1uF | 1 → 5V, 2 → GND | Inferred association with U1 at VCC on 5V | [B7](../../../functional_block_communication_usb_uart_ft231/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
