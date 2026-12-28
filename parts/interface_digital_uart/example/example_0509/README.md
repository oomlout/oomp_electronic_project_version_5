<!-- atlas-category:start -->
# UART · L86-M33 GNSS

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0509 · f7d9d3

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/README.md) · [Board pattern](../../../board_pattern_gnss_uart/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_hardware_design_sensor_gnss_l86m33_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 54 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| K3 | HEADER_MALE_8X1 | 5 → TX5, 6 → RX5 | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_1318/README.md) |
| U1 | NMOS-DUAL | 3 → RX5, 6 → TX5 | Signal names on the same device | [B1](../../../functional_block_level_translation_mosfet_uart/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on L86-M33 GNSS](summary.svg)](summary.svg)
<!-- atlas-category:end -->
