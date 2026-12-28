<!-- atlas-category:start -->
# USB-C CC termination resistor · Spark Fun Azure Wave Module Thing Plus AW CU488

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0009 · 113898

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_thing_plus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 5.1k | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B17](../../../functional_block_analog_rail_bias/example/example_0941/README.md) |
| R12 | 5.1k | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B18](../../../functional_block_analog_rail_bias/example/example_0942/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
