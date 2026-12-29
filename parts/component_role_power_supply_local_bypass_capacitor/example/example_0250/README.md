<!-- atlas-category:start -->
# Local bypass capacitor · RFID USB Reader

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0250 · 449334

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_rfid_usb_reader_rfid_usb_reader_current/README.md) · [Board pattern](../../../board_pattern_radio_rfid_reader/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_rfid_usb_reader_rfid_usb_reader_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 10uF | + → VCC, - → GND | Inferred association with U5 at VCC on VCC | [B7](../../../functional_block_communication_usb_uart_ch340/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
