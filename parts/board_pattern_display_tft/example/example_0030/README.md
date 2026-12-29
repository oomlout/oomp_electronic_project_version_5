<!-- pattern-examples:start -->
# Adafruit RA8875 TFT Breakout · example_0030

[board_pattern_display_tft](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ra8875_breakout_board_pcb_adafruit_ra8875_tft_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7745b)

[<img src="../../../oomp_project_github_adafruit_adafruit_ra8875_breakout_board_pcb_adafruit_ra8875_tft_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a7745b modules">](../../../oomp_project_github_adafruit_adafruit_ra8875_breakout_board_pcb_adafruit_ra8875_tft_breakout_current/README.md#inside-the-board)

Source · adafruit · a7745b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ra8875_breakout_board_pcb_adafruit_ra8875_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Controller](../../../../navigation/functional_block/display/controller/ra8875/README.md) | U1 · RA8875 | [B1](../../../functional_block_display_controller_ra8875/example/example_0001/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 20MHz | [B2](../../../functional_block_clock_crystal/example/example_0046/README.md) |
| [Backlight](../../../../navigation/functional_block/display/backlight/README.md) | U3 · TPS61169 | [B3](../../../functional_block_display_backlight/example/example_0010/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 5 × 33 | [B4](../../../functional_block_configuration_resistor_network/example/example_0202/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0203/README.md), [B6](../../../functional_block_configuration_resistor_network/example/example_0204/README.md), [B7](../../../functional_block_configuration_resistor_network/example/example_0205/README.md), [B8](../../../functional_block_configuration_resistor_network/example/example_0206/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U4 · AP2127K-3.3<br>Output bypass C19 | [B9](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0019/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B10](../../../functional_block_analog_capacitor/example/example_0366/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0367/README.md) |
| [Flex](../../../../navigation/functional_block/connector/flex/README.md) | J1 · 40PINFPC_GENERIC | [B12](../../../functional_block_connector_flex/example/example_0009/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 15 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0824/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U5 · 74HC4050 | [B14](../../../functional_block_level_translation_integrated_74hc4050/example/example_0026/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC2 · 74AHC1G125DBV | [B15](../../../functional_block_logic_buffer/example/example_0018/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 10uF + 1 more | [B16](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0577/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0353/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 10uF | [B20](../../../functional_block_power_supply_bypass/example/example_0316/README.md) |
| [+24V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 1uF | [B22](../../../functional_block_power_supply_bypass/example/example_0584/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0584/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB2 · Ferrite | [B25](../../../functional_block_power_supply_ferrite/example/example_0081/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R12 · 10K | [B26](../../../functional_block_programming_reset_bias/example/example_0049/README.md) |
<!-- pattern-examples:end -->
