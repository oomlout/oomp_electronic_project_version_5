<!-- pattern-examples:start -->
# Adafruit E Ink Bonnet for Raspberry Pi · example_0003

[board_pattern_display_e_paper](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b)

[<img src="../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0b993b modules">](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md#inside-the-board)

Source · adafruit · 0b993b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [E paper](../../../../navigation/functional_block/display/e_paper/README.md) | EINK1 · EINK_24PIN_CONNECTOR | [B1](../../../functional_block_display_e_paper/example/example_0003/README.md) |
| [Display bias](../../../../navigation/functional_block/power_supply/display_bias/README.md) | Q5 · IRLML0100 | [B2](../../../functional_block_power_supply_display_bias/example/example_0002/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | U1 · MAX98357A<br>Local bypass C1 (inferred) · Local bypass C2 (inferred) | [B3](../../../functional_block_audio_amplifier/example/example_0001/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0482/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0769/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN2 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0013/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 10K | [B5](../../../functional_block_communication_i2c_pullups/example/example_0004/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100K | [B6](../../../functional_block_analog_rail_bias/example/example_0021/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0022/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R5 · 1K | [B8](../../../functional_block_analog_resistor/example/example_0052/README.md) |
| [GPIO · JST PH](../../../../navigation/functional_block/connector/gpio/jst/ph/2_mm/README.md) | X1 · 3 pads · 2 mm | [B9](../../../functional_block_connector_contact/example/example_0001/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 5 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0050/README.md), [B11](../../../functional_block_connector_header/example/example_0051/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | JP3 · 5 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0052/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 · 82 pads | [B13](../../../functional_block_connector_host_raspberry_pi/example/example_0002/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | SPKR0 · 3.5mm | [B14](../../../functional_block_connector_terminal/example/example_0029/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × EVQQ | [B15](../../../functional_block_input_switch/example/example_0193/README.md), [B16](../../../functional_block_input_switch/example/example_0012/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10uF · 10uF/16V | [B19](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_0449/README.md) |
<!-- pattern-examples:end -->
