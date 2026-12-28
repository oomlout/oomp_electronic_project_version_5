<!-- atlas-category:start -->
# SPI · Spark Fun Artemis Global Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0244 · 88f851

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/README.md) · [Board pattern](../../../board_pattern_gnss_tracker/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SPI0 | CONN_07NO_SILK | 2 → ARTEMIS_D7_MOSI, 3 → ARTEMIS_D6_MISO, 4 → ARTEMIS_D5_SCK | Signal names on the same connector | [B87](../../../functional_block_connector_header/example/example_2248/README.md) |
| U7 | ARTEMIS_MODULESMD | D7 → ARTEMIS_D7_MOSI, ~D5 → ARTEMIS_D5_SCK, ~D6 → ARTEMIS_D6_MISO | Signal names on the same device | [B11](../../../functional_block_controller_module_artemis/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Artemis Global Tracker](summary.svg)](summary.svg)
<!-- atlas-category:end -->
