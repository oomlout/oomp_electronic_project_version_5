<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit OV5640 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0226 · 5b44ab

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ov5640_camera_breakout_pcb_adafruit_ov5640_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B3](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md) |
| C13 | 10uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B3](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md) |
| C7 | 0.1uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B3](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md) |
| C8 | 1.0uF | 1 → 1.5V, 2 → GND | Recorded association with U1 at OUT on 1.5V | [B3](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0001/README.md) |
| C3 | 10uF | 1 → 2.8V, 2 → GND | Recorded association with U2 at OUT on 2.8V | [B4](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0002/README.md) |
| C5 | 0.1uF | 1 → 2.8V, 2 → GND | Recorded association with U2 at OUT on 2.8V | [B4](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0002/README.md) |
| C9 | 10uF | 1 → 2.8V, 2 → GND | Recorded association with U2 at OUT on 2.8V | [B4](../../../functional_block_power_supply_linear_regulator_tlv743/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
