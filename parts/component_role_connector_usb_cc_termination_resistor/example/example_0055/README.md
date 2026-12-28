<!-- atlas-category:start -->
# USB-C CC termination resistor · Spark Fun RTK Facet External Connector

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0055 · 8bb00f

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/README.md) · [Board pattern](../../../board_pattern_interface_rtk_adapter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_connector_spark_fun_rtk_facet_external_connector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 5.1k | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B2](../../../functional_block_analog_rail_bias/example/example_1553/README.md) |
| R17 | 5.1k | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B3](../../../functional_block_analog_rail_bias/example/example_1554/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
