<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Neo Pixel Driver BFF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0740 · cc30f0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current/README.md) · [Board pattern](../../../board_pattern_lighting/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → +5V, 2 → GND | Recorded association with IC2 at VCC on +5V | [B1](../../../functional_block_communication_buffer_74ahct1g125/example/example_0001/README.md) |
| C4 | 1uF | 1 → +5V, 2 → GND | Recorded association with IC2 at VCC on +5V | [B1](../../../functional_block_communication_buffer_74ahct1g125/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
