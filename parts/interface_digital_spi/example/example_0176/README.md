<!-- atlas-category:start -->
# SPI · Spark Fun Badger Stick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0176 · 605436

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 66.04 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | M12LOCK_NO_SILK | 9 → SCK, 10 → MISO, 11 → MOSI | Signal names on the same connector | [B17](../../../functional_block_connector_header/example/example_1980/README.md) |
| U2 | ATMEGA328P_TQFP | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Badger Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
