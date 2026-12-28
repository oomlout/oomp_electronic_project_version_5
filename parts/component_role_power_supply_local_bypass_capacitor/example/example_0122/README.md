<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Itsy Bitsy RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0122 · 1f2a53

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 1uF | 1 → 1.2V, 2 → GND | Recorded association with IC3 at DVDD on 1.2V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0005/README.md) |
| C3 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC3 at DVDD on 1.2V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0005/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 1.2V | Recorded association with IC3 at DVDD on 1.2V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0005/README.md) |
| C10 | 0.1uF | 1 → +3V3, 2 → GND | Inferred association with U1 at VCC on +3V3 | [B14](../../../functional_block_memory_flash/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
