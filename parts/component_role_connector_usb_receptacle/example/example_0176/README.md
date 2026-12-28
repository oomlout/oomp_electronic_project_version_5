<!-- atlas-category:start -->
# USB receptacle · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0176 · 9e3c8c

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB_C5 | A5 → N$9, A6 → DP_HV, A7 → D-_HV, B5 → N$10, B6 → DP_HV, B7 → D-_HV, GND → GND, GND2 → GND, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B18](../../../functional_block_connector_usb/example/example_0307/README.md) |
| JP14 | USB_SOLDER_PADS | D+ → DP_HV, D- → D-_HV, GND → GND, VBUS → V_USB | USB connector candidate with data pair | [B16](../../../functional_block_connector_contact/example/example_0351/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
