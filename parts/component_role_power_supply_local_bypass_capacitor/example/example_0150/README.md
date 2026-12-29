<!-- atlas-category:start -->
# Local bypass capacitor · SPI FRAM 2 and 4 Mbit

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0150 · 287d72

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fram_breakout_pcb_spi_fram_2_and_4_mbit_current/README.md) · [Board pattern](../../../board_pattern_storage_fram/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fram_breakout_pcb_spi_fram_2_and_4_mbit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B5](../../../functional_block_memory_spi/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
