<!-- atlas-category:start -->
# SPI · Dead On RTC DS3234 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0060 · 246972

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_dead_on_rtc_dead_on_rtc_ds3234_breakout_current/README.md) · [Board pattern](../../../board_pattern_clock_realtime_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_dead_on_rtc_dead_on_rtc_ds3234_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | M07 | 2 → MOSI, 3 → MISO, 4 → SCLK | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_1570/README.md) |
| U1 | DS3234 | 17 → MOSI, 18 → SCLK, 19 → MISO, 20 → SCLK | Signal names on the same device | [B1](../../../functional_block_clock_realtime_ds3234/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Dead On RTC DS3234 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
