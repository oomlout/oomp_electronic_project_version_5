<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit Metro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0054 · 89d7b0

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R19 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B15](../../../functional_block_analog_rail_bias/example/example_0545/README.md) |
| R20 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B16](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
