<!-- atlas-category:start -->
# Regulating element · Adafruit OV5640 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0288 · 5b44ab

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TLV74315 | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.5V | Primary device in power supply/linear regulator/tlv743 | [B3](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md) |
| U2 | TLV74328 | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 2.8V | Primary device in power supply/linear regulator/tlv743 | [B4](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
