<!-- pattern-examples:start -->
# Spark Fun GNSS NEO M9 N · example_0002

[board_pattern_gnss_function_card](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8875f)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f8875f modules">](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/README.md#inside-the-board)

Source · sparkfun · f8875f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0384/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R13 · 33 | [B2](../../../functional_block_configuration_resistor_network/example/example_0379/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R7 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0235/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | LED1 · BLUE | [B4](../../../functional_block_indicator_activity/example/example_0382/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0362/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · 3.3V<br>Input bypass C6 · Output bypass C4 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0117/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 47pF | [B7](../../../functional_block_analog_capacitor/example/example_1766/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1767/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 0.5A/40V/420mV | [B9](../../../functional_block_analog_diode/example/example_0604/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 2 × 100k + 1 more | [B10](../../../functional_block_analog_rail_bias/example/example_1565/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0894/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_2099/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_2100/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_2101/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_2102/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 27 · 3.3k | [B16](../../../functional_block_analog_resistor/example/example_1352/README.md), [B17](../../../functional_block_analog_resistor/example/example_1353/README.md), [B18](../../../functional_block_analog_resistor/example/example_1354/README.md) |
| [Switch](../../../../navigation/functional_block/analog/switch/README.md) | 2 × 74LVC4066D_QUAD_BILATERAL_SWITCH | [B19](../../../functional_block_analog_switch/example/example_0014/README.md), [B20](../../../functional_block_analog_switch/example/example_0015/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · 6.8MM_COIN_CELL | [B21](../../../functional_block_battery_coin_cell/example/example_0041/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U1 · U-BLOX_NEO-M9N<br>Local bypass C2 (inferred) | [B22](../../../functional_block_communication_gnss/example/example_0026/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_1223/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | WP0 · JUMPER-SMT_2_NO_SILK | [B23](../../../functional_block_configuration_strap/example/example_1144/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/card_edge/micromod/README.md) | J1 · MICROMOD_FUNCTION_STANDARD | [B24](../../../functional_block_connector_card_edge_micromod/example/example_0007/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | E1 · U.FL | [B25](../../../functional_block_connector_coax/example/example_0018/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 3 pads · 2.54 mm · 2 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_2969/README.md), [B27](../../../functional_block_connector_header/example/example_2970/README.md) |
| [Inverter](../../../../navigation/functional_block/logic/inverter/README.md) | U4 · 74HC1G04 | [B28](../../../functional_block_logic_inverter/example/example_0013/README.md) |
| [Eeprom](../../../../navigation/functional_block/memory/eeprom/README.md) | U3 · EEPROM<br>Local bypass C8 (inferred) | [B29](../../../functional_block_memory_eeprom/example/example_0024/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B31](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 120Ω | [B34](../../../functional_block_power_supply_ferrite/example/example_0162/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | PESD0402-0402T · PRTR5V0U2F | [B35](../../../functional_block_protection_transient_suppression/example/example_0114/README.md), [B36](../../../functional_block_protection_transient_suppression/example/example_0115/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3X4 | [B37](../../../functional_block_test_contact/example/example_1193/README.md) |
<!-- pattern-examples:end -->
