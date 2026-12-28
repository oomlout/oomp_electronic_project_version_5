<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Si471x PCB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0320 · e15d81

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_si4713_pcb_adafruit_si471x_pcb_current/README.md) · [Board pattern](../../../board_pattern_radio_fm_transmitter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_si4713_pcb_adafruit_si471x_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → +3V3, 2 → RST | Reset connected to +3V3 | [B10](../../../functional_block_analog_rail_bias/example/example_0623/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
