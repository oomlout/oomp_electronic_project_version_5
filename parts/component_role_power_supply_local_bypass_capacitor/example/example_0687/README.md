<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit QT Py ESP32 C3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0687 · bb6a49

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDA on 3.3V | [B2](../../../functional_block_controller_microcontroller_esp32/example/example_0026/README.md) |
| C16 | 0.01uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDA on 3.3V | [B2](../../../functional_block_controller_microcontroller_esp32/example/example_0026/README.md) |
| C8 | 22uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDA on 3.3V | [B2](../../../functional_block_controller_microcontroller_esp32/example/example_0026/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
