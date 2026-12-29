<!-- pattern-examples:start -->
# Adafruit 3.5in 480x320 Feather Wing · example_0015

[board_pattern_display](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a67888)

[<img src="../../../oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a67888 modules">](../../../oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/README.md#inside-the-board)

Source · adafruit · a67888 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_3_5in_tft_featherwing_pcb_adafruit_3_5in_480x320_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | IC4 · APX803-SAG | [B1](../../../functional_block_programming_reset/example/example_0062/README.md) |
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D3 · MBR120 | [B2](../../../functional_block_power_supply_diode_or/example/example_0015/README.md) |
| [Backlight](../../../../navigation/functional_block/drive/backlight/README.md) | U3 · FAN5333BSX | [B3](../../../functional_block_drive_backlight/example/example_0024/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | X2 · 3.5" TFT | [B4](../../../functional_block_display_panel/example/example_0031/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100K · 10K | [B5](../../../functional_block_analog_rail_bias/example/example_0467/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0468/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0469/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0470/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × SOLDERJUMPER_CLOSED | [B9](../../../functional_block_configuration_strap/example/example_0356/README.md), [B10](../../../functional_block_configuration_strap/example/example_0257/README.md), [B11](../../../functional_block_configuration_strap/example/example_0079/README.md), [B12](../../../functional_block_configuration_strap/example/example_0358/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | MS2 · 56 pads | [B13](../../../functional_block_connector_feather/example/example_0019/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EVQQ2 · Slide Switch | [B14](../../../functional_block_input_switch/example/example_0272/README.md), [B15](../../../functional_block_input_switch/example/example_0273/README.md) |
| [Touch](../../../../navigation/functional_block/input/touch/README.md) | U2 · STMPE811<br>Local bypass C3 (inferred) | [B16](../../../functional_block_input_touch/example/example_0003/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · MicroSD | [B17](../../../functional_block_memory_removable/example/example_0040/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF · 1uF | [B18](../../../functional_block_power_supply_bypass/example/example_0769/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0769/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0580/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10uF · 1uF | [B20](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0229/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 26 × TESTPOINTPAD2MM | [B24](../../../functional_block_test_contact/example/example_0380/README.md), [B25](../../../functional_block_test_contact/example/example_0370/README.md), [B26](../../../functional_block_test_contact/example/example_0371/README.md), [B27](../../../functional_block_test_contact/example/example_0372/README.md), [B28](../../../functional_block_test_contact/example/example_0373/README.md), [B29](../../../functional_block_test_contact/example/example_0374/README.md), [B30](../../../functional_block_test_contact/example/example_0375/README.md), [B31](../../../functional_block_test_contact/example/example_0376/README.md), [B32](../../../functional_block_test_contact/example/example_0377/README.md), [B33](../../../functional_block_test_contact/example/example_0378/README.md), [B34](../../../functional_block_test_contact/example/example_0379/README.md), [B35](../../../functional_block_test_contact/example/example_0274/README.md), [B36](../../../functional_block_test_contact/example/example_0381/README.md), [B37](../../../functional_block_test_contact/example/example_0382/README.md), [B38](../../../functional_block_test_contact/example/example_0383/README.md), [B39](../../../functional_block_test_contact/example/example_0384/README.md), [B40](../../../functional_block_test_contact/example/example_0385/README.md), [B41](../../../functional_block_test_contact/example/example_0386/README.md), [B42](../../../functional_block_test_contact/example/example_0387/README.md), [B43](../../../functional_block_test_contact/example/example_0388/README.md), [B44](../../../functional_block_test_contact/example/example_0275/README.md), [B45](../../../functional_block_test_contact/example/example_0391/README.md), [B46](../../../functional_block_test_contact/example/example_0392/README.md), [B47](../../../functional_block_test_contact/example/example_0393/README.md), [B48](../../../functional_block_test_contact/example/example_0394/README.md), [B49](../../../functional_block_test_contact/example/example_0395/README.md) |
<!-- pattern-examples:end -->
