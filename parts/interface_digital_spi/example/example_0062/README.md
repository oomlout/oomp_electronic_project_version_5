<!-- atlas-category:start -->
# SPI · Artemis Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0062 · 267692

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_161X16_SM_SQ_NOSILK | 11 → ~{D13/SCK}, 12 → ~{D11/MOSI}, 13 → ~{D12/MISO} | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_1581/README.md) |
| U3 | ARTEMIS_MODULESMD | D7 → ~{D11/MOSI}, ~D5 → ~{D13/SCK}, ~D6 → ~{D12/MISO} | Signal names on the same device | [B9](../../../functional_block_controller_module_artemis/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Artemis Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
