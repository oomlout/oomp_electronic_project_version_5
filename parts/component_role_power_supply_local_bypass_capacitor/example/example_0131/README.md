<!-- atlas-category:start -->
# Local bypass capacitor · Raspberry Pi Pico 2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0131 · 231741

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100nF | 1 → +1V1, 2 → GND | Recorded association with U2 at DVDD on +1V1 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0020/README.md) |
| C2 | 100nF | 1 → +1V1, 2 → GND | Recorded association with U2 at DVDD on +1V1 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0020/README.md) |
| C3 | 1uF | 1 → +1V1, 2 → GND | Recorded association with U2 at DVDD on +1V1 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0020/README.md) |
| C15 | 100nF | 1 → +3.3V, 2 → GND | Inferred association with U3 at VCC on +3.3V | [B25](../../../functional_block_memory_flash/example/example_0039/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
