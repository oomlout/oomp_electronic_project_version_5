<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Itsy Bitsy RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0080 · 1f2a53

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0008/README.md) |
| C13 | 0.1uF | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0008/README.md) |
| C8 | 10µF | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0008/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
