<!-- pattern-examples:start -->
# 128x64 Mono OLED PCB v2 · example_0004

[board_pattern_display_oled](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34505c)

[<img src="../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/oomp_normalized/presentation/module_square.svg" width="540" alt="34505c modules">](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/README.md#inside-the-board)

Source · adafruit · 34505c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_128x64_mono_oled_v2_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Panel](../../../../navigation/functional_block/display/panel/oled/README.md) | U1 · UG-2864HSWEG01<br>Local bypass C5 | [B1](../../../functional_block_display_panel_oled/example/example_0003/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0009/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0010/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) | U2 · VREG_SOT23-5<br>Input bypass C1 · Output bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0002/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3 × 1N4148 | [B5](../../../functional_block_analog_diode/example/example_0134/README.md), [B6](../../../functional_block_analog_diode/example/example_0077/README.md), [B7](../../../functional_block_analog_diode/example/example_0135/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0165/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0167/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0166/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R6 · 10K | [B11](../../../functional_block_configuration_address_bias/example/example_0007/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | 2 × SOLDERJUMPERREFLOW_NOPASTE | [B12](../../../functional_block_configuration_mode/example/example_0005/README.md), [B13](../../../functional_block_configuration_mode/example/example_0006/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0308/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0742/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0742/README.md) |
<!-- pattern-examples:end -->
