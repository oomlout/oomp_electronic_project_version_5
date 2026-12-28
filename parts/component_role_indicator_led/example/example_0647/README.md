<!-- atlas-category:start -->
# Indicator LED · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0647 · b2418a

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | BLUE | A → Net-(D1-PadA), C → GPIO | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_activity/example/example_0799/README.md) |
| D2 | Yellow | A → Net-(D2-PadA), C → POWER_PDO3 | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0800/README.md) |
| D3 | GREEN | A → Net-(D3-PadA), C → POWER_PDO2 | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0801/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
