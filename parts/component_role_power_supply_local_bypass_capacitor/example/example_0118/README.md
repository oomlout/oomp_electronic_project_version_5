<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0118 · 1eab69

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C20 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B80](../../../functional_block_memory_ram/example/example_0002/README.md) |
| C41 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at AVDD on 3.3V | [B47](../../../functional_block_audio_dac/example/example_0002/README.md) |
| C53 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VCC on 3.3V | [B78](../../../functional_block_logic_buffer/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
