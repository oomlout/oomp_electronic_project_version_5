<!-- pattern-examples:start -->
# Spark Fun Pro Micro RP2040 · example_0018

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3ec36)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f3ec36 modules">](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/README.md#inside-the-board)

Source · sparkfun · f3ec36 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | USB Female Type C Connector · USB_SOLDER_PADS | [B1](../../../functional_block_connector_usb/example/example_0380/README.md), [B20](../../../functional_block_connector_usb/example/example_0381/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz | [B2](../../../functional_block_clock_crystal/example/example_0191/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0188/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0292/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 2.2k | [B5](../../../functional_block_communication_i2c_pullups/example/example_0333/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | U2 · RP2040<br>Local bypass C12 · Local bypass C14 (inferred) · Local bypass C15 · Local bypass C16 (inferred) · Local bypass C17 (inferred) · Local bypass C21 (inferred) · Local bypass C9 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1150/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · 3.3V<br>Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0153/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 10uF + 1 more | [B8](../../../functional_block_analog_capacitor/example/example_1737/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1738/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1197/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 3A/10V/280mV | [B11](../../../functional_block_analog_diode/example/example_0499/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10k · 200 | [B12](../../../functional_block_analog_rail_bias/example/example_1420/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_2063/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k · 2 × 27 | [B14](../../../functional_block_analog_resistor/example/example_1317/README.md), [B15](../../../functional_block_analog_resistor/example/example_0847/README.md), [B16](../../../functional_block_analog_resistor/example/example_0849/README.md), [B17](../../../functional_block_analog_resistor/example/example_0848/README.md) |
| [Castellated](../../../../navigation/functional_block/connector/castellated/README.md) | 2 × CONN_12CASTLE | [B18](../../../functional_block_connector_castellated/example/example_0035/README.md), [B19](../../../functional_block_connector_castellated/example/example_0036/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · Boot | [B21](../../../functional_block_input_switch/example/example_0716/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | U3 · WS2812-2020 | [B22](../../../functional_block_lighting_addressable_led_ws2812/example/example_0096/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · W25QXX128MBIT<br>Local bypass C23 (inferred) · Local bypass C29 (inferred) | [B23](../../../functional_block_memory_flash/example/example_0047/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1150/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B30](../../../functional_block_programming_reset/example/example_0218/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R2 · 10k | [B31](../../../functional_block_programming_reset_bias/example/example_0175/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V 0.5A | [B32](../../../functional_block_protection_overcurrent/example/example_0063/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TEST-POINT3X5 | [B33](../../../functional_block_test_contact/example/example_0766/README.md), [B34](../../../functional_block_test_contact/example/example_0771/README.md), [B35](../../../functional_block_test_contact/example/example_1155/README.md) |
<!-- pattern-examples:end -->
