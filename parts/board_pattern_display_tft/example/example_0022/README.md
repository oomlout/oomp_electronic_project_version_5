<!-- pattern-examples:start -->
# Adafruit TFT 2.8in Resistive Touchshield · example_0022

[board_pattern_display_tft](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e9daf)

[<img src="../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5e9daf modules">](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/README.md#inside-the-board)

Source · adafruit · 5e9daf · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0075/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0024/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0025/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | TFT1 · DISP_LCD_240X320_50PIN_2.8IN | [B4](../../../functional_block_display_panel/example/example_0020/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U1 · AP2127K-3.3<br>Input bypass C5 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0011/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3 | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0024/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B7](../../../functional_block_analog_capacitor/example/example_0506/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0507/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B9](../../../functional_block_analog_diode/example/example_0106/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 10K | [B10](../../../functional_block_configuration_address_bias/example/example_0027/README.md), [B11](../../../functional_block_configuration_address_bias/example/example_0028/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 68 ohm · 10K | [B12](../../../functional_block_analog_rail_bias/example/example_0270/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0271/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0272/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0273/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0274/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 10K | [B17](../../../functional_block_analog_resistor/example/example_0160/README.md), [B18](../../../functional_block_analog_resistor/example/example_0161/README.md), [B19](../../../functional_block_analog_resistor/example/example_0162/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · BSS138 | [B20](../../../functional_block_analog_transistor/example/example_0025/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | A0 · A1 | [B21](../../../functional_block_configuration_address/example/example_0036/README.md), [B22](../../../functional_block_configuration_address/example/example_0037/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × SOLDERJUMPER · 4 × SOLDERJUMPERCLOSED + 1 more | [B23](../../../functional_block_configuration_strap/example/example_0143/README.md), [B24](../../../functional_block_configuration_strap/example/example_0144/README.md), [B25](../../../functional_block_configuration_strap/example/example_0145/README.md), [B26](../../../functional_block_configuration_strap/example/example_0146/README.md), [B27](../../../functional_block_configuration_strap/example/example_0147/README.md), [B28](../../../functional_block_configuration_strap/example/example_0148/README.md), [B29](../../../functional_block_configuration_strap/example/example_0149/README.md), [B30](../../../functional_block_configuration_strap/example/example_0150/README.md), [B31](../../../functional_block_configuration_strap/example/example_0151/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/multi_bank/README.md) | ARD0 · 38 pads | [B32](../../../functional_block_connector_arduino/example/example_0012/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW2 · RA TACT | [B33](../../../functional_block_input_switch/example/example_0158/README.md) |
| [Touch](../../../../navigation/functional_block/input/touch/tsc2007/README.md) | IC2 · TSC2007PW | [B34](../../../functional_block_input_touch_tsc2007/example/example_0001/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U3 · 74HC4050<br>Local bypass C2 (inferred) | [B35](../../../functional_block_level_translation_integrated_74hc4050/example/example_0016/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · MicroSD | [B36](../../../functional_block_memory_removable/example/example_0025/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 10uF · 0.1uF | [B38](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | IC1 · RESET_SUPERVISORAPX80X_SA | [B43](../../../functional_block_programming_reset/example/example_0041/README.md) |
<!-- pattern-examples:end -->
