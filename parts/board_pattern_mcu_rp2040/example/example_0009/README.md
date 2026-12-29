<!-- pattern-examples:start -->
# Adafruit KB2040 · example_0009

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4266)

[<img src="../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4b4266 modules">](../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/README.md#inside-the-board)

Source · adafruit · 4b4266 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 12MHZ | [B1](../../../functional_block_clock_crystal_network/example/example_0005/README.md) |
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | SW3 · KMR2 | [B2](../../../functional_block_programming_boot/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB TYPE C | [B3](../../../functional_block_connector_usb/example/example_0053/README.md) |
| [Rail isolation](../../../../navigation/functional_block/power_supply/rail_isolation/README.md) | R8 · FUSE | [B4](../../../functional_block_power_supply_rail_isolation/example/example_0001/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B5](../../../functional_block_connector_i2c_stemma_qt/example/example_0065/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · GREEN | [B6](../../../functional_block_indicator_status_power/example/example_0041/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 5.1K | [B7](../../../functional_block_communication_i2c_pullups/example/example_0026/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC2 · RP2040_QFN56<br>Local bypass C11 · Local bypass C12 · Local bypass C7 | [B8](../../../functional_block_controller_microcontroller_rp2040/example/example_0009/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C6 · Output bypass C10 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0021/README.md) |
| [Pullup](../../../../navigation/functional_block/configuration/pullup/README.md) | R5 · 10K | [B10](../../../functional_block_configuration_pullup/example/example_0012/README.md) |
| [Castellated](../../../../navigation/functional_block/connector/castellated/README.md) | 2 × HEADER-1X13_CASTEL | [B11](../../../functional_block_connector_castellated/example/example_0006/README.md), [B12](../../../functional_block_connector_castellated/example/example_0007/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B_SK6805_1515 | [B13](../../../functional_block_indicator_addressable_led/example/example_0021/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · 8MB QSPI Flash<br>Local bypass C15 (inferred) | [B14](../../../functional_block_memory_flash/example/example_0013/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0752/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0674/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0674/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0674/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW2 · KMR2 | [B19](../../../functional_block_programming_reset/example/example_0099/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R9 · 10K | [B20](../../../functional_block_programming_reset_bias/example/example_0025/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MMNO | [B21](../../../functional_block_test_contact/example/example_0051/README.md) |
<!-- pattern-examples:end -->
