<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Feather 328 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0249 · 44504f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10µF | 1 → VBAT, 2 → GND | Recorded association with U3 at VBAT on VBAT | [B2](../../../functional_block_battery_charger/example/example_0007/README.md) |
| C11 | 1uF | 1 → Net-(IC1A-VDD), 2 → GND | Recorded association with IC1 at VIO on Net-(IC1A-VDD) | [B4](../../../functional_block_communication_usb_uart_cp2104/example/example_0003/README.md) |
| C10 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with IC2 at AVCC on 3.3V | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0003/README.md) |
| C9 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with IC2 at VCC on 3.3V | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
