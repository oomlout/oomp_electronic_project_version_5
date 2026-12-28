<!-- atlas-category:start -->
# Local bypass capacitor · u-blox NEO-F10N

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0180 · 3053ef

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/README.md) · [Board pattern](../../../board_pattern_communication_gnss/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C16 | 0.1uF | 1 → 3.3V_A, 2 → GND | Recorded association with U3 at VCC on 3.3V_A | [B3](../../../functional_block_communication_gnss_neo_f10n/example/example_0001/README.md) |
| C12 | 0.1uF | 1 → VBUS, 2 → GND | Inferred association with U8 at VCC on VBUS | [B12](../../../functional_block_communication_usb_uart_ch340/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
