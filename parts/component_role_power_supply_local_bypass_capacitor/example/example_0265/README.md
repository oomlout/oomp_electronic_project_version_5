<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Py Portal Titano

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0265 · 48d350

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_titano_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_titano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C20 | 10uF | 1 → +5V, 2 → GND | Inferred association with IC2 at VDD on +5V | [B32](../../../functional_block_audio_amplifier/example/example_0008/README.md) |
| C3 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VCC on 3.3V | [B46](../../../functional_block_memory_flash/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
