<!-- pattern-examples:start -->
# Adafruit Lo Ra Radio Bonnet with OLED · example_0006

[board_pattern_radio_lora](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00edd)

[<img src="../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f00edd modules">](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/README.md#inside-the-board)

Source · adafruit · f00edd · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Panel](../../../../navigation/functional_block/display/panel/oled/README.md) | LCD1 · OLED 128x32 | [B1](../../../functional_block_display_panel_oled/example/example_0017/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R5 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0290/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0064/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U4 · RFM69/9x | [B4](../../../functional_block_communication_radio/example/example_0008/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 8 × SOLDERJUMPERCLOSED | [B5](../../../functional_block_configuration_strap/example/example_0377/README.md), [B6](../../../functional_block_configuration_strap/example/example_0381/README.md), [B7](../../../functional_block_configuration_strap/example/example_0382/README.md), [B8](../../../functional_block_configuration_strap/example/example_0383/README.md), [B9](../../../functional_block_configuration_strap/example/example_0384/README.md), [B10](../../../functional_block_configuration_strap/example/example_0378/README.md), [B11](../../../functional_block_configuration_strap/example/example_0379/README.md), [B12](../../../functional_block_configuration_strap/example/example_0380/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | X1 · uFL/SMA | [B13](../../../functional_block_connector_antenna/example/example_0012/README.md) |
| [Antenna feed header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | JP6 · 1 pads | [B14](../../../functional_block_connector_header/example/example_1199/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 25 pads · 2.54 mm · 5 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1200/README.md), [B18](../../../functional_block_connector_header/example/example_1203/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP2 · 3 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_1201/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 5 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_1202/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 · 82 pads | [B19](../../../functional_block_connector_host_raspberry_pi/example/example_0021/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 3 × 6mm | [B20](../../../functional_block_input_switch/example/example_0394/README.md), [B21](../../../functional_block_input_switch/example/example_0395/README.md), [B22](../../../functional_block_input_switch/example/example_0396/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B23](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | IC5 · APX803 | [B25](../../../functional_block_programming_reset/example/example_0088/README.md) |
<!-- pattern-examples:end -->
