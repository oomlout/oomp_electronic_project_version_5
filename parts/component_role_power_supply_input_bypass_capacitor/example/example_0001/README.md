<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Metro RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0001 · 001761

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C32 | 10uF | 1 → GND, 2 → +5V | Recorded association with U2 at IN on +5V | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0001/README.md) |
| C9 | 10uF | 1 → GND, 2 → +5V | Recorded association with U2 at IN on +5V | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0001/README.md) |
| C31 | 10uF | 1 → GND, 2 → VIN | Inferred association with IC1 at VIN on VIN | [B1](../../../functional_block_power_supply_switching_converter_tps563201/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
