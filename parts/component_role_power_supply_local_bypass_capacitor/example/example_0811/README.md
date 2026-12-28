<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit HUZZAH32 ESP32 Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0811 · e2d1f7

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10µF | 1 → VBAT, 2 → GND | Recorded association with U3 at VBAT on VBAT | [B2](../../../functional_block_battery_charger/example/example_0022/README.md) |
| C1 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VIO on 3.3V | [B10](../../../functional_block_communication_usb_uart_cp2104/example/example_0011/README.md) |
| C7 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VIO on 3.3V | [B10](../../../functional_block_communication_usb_uart_cp2104/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
