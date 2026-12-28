<!-- atlas-category:start -->
# SPI · exp Lo Ra BLE Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0024 · 11dbdf

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_161X16_SM_SQ_NOSILK | 11 → ~{D13/SCK}, 12 → ~{D11/MOSI}, 13 → ~{D12/MISO} | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1581/README.md) |
| U3 | NM180100 | G3 → ~{D12/MISO}, H9 → ~{D11/MOSI}, J8 → ~{D13/SCK} | Signal names on the same device | [B20](../../../functional_block_communication_radio_nm180100/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on exp Lo Ra BLE Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
