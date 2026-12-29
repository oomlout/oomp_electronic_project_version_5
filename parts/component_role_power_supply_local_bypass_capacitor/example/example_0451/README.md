<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun USB RS485 Converter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0451 · 7b2ba0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U2 at VCC on VCC | [B5](../../../functional_block_communication_rs485_transceiver/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
