<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit MEMENTO Camera Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0485 · 85c8a3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/README.md) · [Board pattern](../../../board_pattern_camera_digital/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_memento_pcb_adafruit_memento_camera_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VDD on 3.3V | [B59](../../../functional_block_audio_microphone/example/example_0007/README.md) |
| C17 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VDD on 3.3V | [B59](../../../functional_block_audio_microphone/example/example_0007/README.md) |
| C34 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VDD on 3.3V | [B59](../../../functional_block_audio_microphone/example/example_0007/README.md) |
| C35 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VDD on 3.3V | [B59](../../../functional_block_audio_microphone/example/example_0007/README.md) |
| C36 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VDD on 3.3V | [B59](../../../functional_block_audio_microphone/example/example_0007/README.md) |
| C7 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U7 at VDD on 3.3V | [B59](../../../functional_block_audio_microphone/example/example_0007/README.md) |
| C8 | 10uF | 1 → VBAT, 2 → GND | Inferred association with U2 at VBAT on VBAT | [B1](../../../functional_block_battery_charger/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
