<!-- pattern-examples:start -->
# Adafruit QT2040 Trinkey · example_0001

[board_pattern_interface_usb_i2c](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b7d51)

[<img src="../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2b7d51 modules">](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/README.md#inside-the-board)

Source · adafruit · 2b7d51 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · interface · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 12MHZ | [B1](../../../functional_block_clock_crystal_network/example/example_0003/README.md) |
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | SW3 · SWITCH_SPST_TACT_RA | [B2](../../../functional_block_programming_boot/example/example_0003/README.md) |
| [Usb filter](../../../../navigation/functional_block/communication/usb_filter/README.md) | X1 · USB_TYPEAPCB | [B3](../../../functional_block_communication_usb_filter/example/example_0003/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0040/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 10K | [B5](../../../functional_block_configuration_resistor_network/example/example_0058/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC2 · RP2040_QFN56<br>Local bypass C11 · Local bypass C7 | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0007/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C1 · Output bypass C14 · Output bypass C8 · Output bypass C9 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0013/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B_SK6805_1515 | [B8](../../../functional_block_indicator_addressable_led/example/example_0009/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · 8MB | [B9](../../../functional_block_memory_flash/example/example_0009/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B10](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_0483/README.md) |
| [1.2V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 1uF | [B12](../../../functional_block_power_supply_bypass/example/example_0242/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW2 · SWITCH_SPST_TACT_RA | [B13](../../../functional_block_programming_reset/example/example_0016/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TESTPOINTROUND1.5MMNO | [B14](../../../functional_block_test_contact/example/example_0174/README.md), [B15](../../../functional_block_test_contact/example/example_0051/README.md) |
<!-- pattern-examples:end -->
