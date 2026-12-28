<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Feather 32u4 RFMxx

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0758 · d2c3a7

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0028/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10µF | 1 → VBAT, 2 → GND | Recorded association with U3 at VBAT on VBAT | [B3](../../../functional_block_battery_charger/example/example_0011/README.md) |
| C9 | 1uF | 1 → +3V3, 2 → GND | Recorded association with IC1 at AVCC on +3V3 | [B6](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0008/README.md) |
| C1 | 10uF | 1 → +3V3, 2 → GND | Inferred association with U4 at VDD on +3V3 | [B11](../../../functional_block_communication_radio/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
