<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit Feather RP2040 Prop Maker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0080 · ef9673

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B22](../../../functional_block_analog_rail_bias/example/example_0244/README.md) |
| R13 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B23](../../../functional_block_analog_rail_bias/example/example_0245/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
