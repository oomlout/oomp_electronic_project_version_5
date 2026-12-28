<!-- atlas-category:start -->
# Reset bias resistor · Adafruit RFM+Lo Ra Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0197 · 8702d6

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rfm_lo_ra_radio_breakout_pcb_adafruit_rfm_lo_ra_breakout_current/README.md) · [Board pattern](../../../board_pattern_radio_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rfm_lo_ra_radio_breakout_pcb_adafruit_rfm_lo_ra_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 100K | 1 → RST_5V, 2 → VIN | Reset connected to VIN | [B4](../../../functional_block_analog_rail_bias/example/example_0382/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
