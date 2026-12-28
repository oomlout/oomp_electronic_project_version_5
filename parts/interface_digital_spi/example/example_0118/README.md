<!-- atlas-category:start -->
# SPI · Adafruit Metro M7 i MX RT1011 with Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0118 · 44a5cf

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | IMX_RT1010 | 52 → SCK, 56 → MOSI, 57 → MISO, 65 → FLASH_SCK | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_imxrt1010/example/example_0002/README.md) |
| ICSP0 | 2x3M | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B37](../../../functional_block_connector_header/example/example_0389/README.md) |
| X6 | ESP32_WROOM32 | 13 → MOSI, 30 → SCK, 37 → ESP_MISO | Signal names on the same connector | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Metro M7 i MX RT1011 with Air Lift](summary.svg)](summary.svg)
<!-- atlas-category:end -->
