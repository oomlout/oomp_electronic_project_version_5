<!-- atlas-category:start -->
# USB-C CC termination resistor · Spark Fun Tsunami Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0051 · 85914d

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R49 | 5.1k | 1 → DGND, 2 → CC2 | USB configuration channel connected to DGND | [B89](../../../functional_block_analog_rail_bias/example/example_1523/README.md) |
| R50 | 5.1k | 1 → DGND, 2 → CC1 | USB configuration channel connected to DGND | [B90](../../../functional_block_analog_rail_bias/example/example_1524/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
