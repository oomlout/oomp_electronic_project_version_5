<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit 1.54in e Ink Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0031 · 0ab7f0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B11](../../../functional_block_memory_sram_spi/example/example_0001/README.md) |
| C15 | 10uF/10V+ | 1 → GND, 2 → 3.3V | Inferred association with U4 at VCC on 3.3V | [B11](../../../functional_block_memory_sram_spi/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
