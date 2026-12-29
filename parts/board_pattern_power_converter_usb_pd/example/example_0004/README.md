<!-- pattern-examples:start -->
# USB-C Power Delivery Adapter · example_0004

[board_pattern_power_converter_usb_pd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=34464a)

[<img src="../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/presentation/module_square.svg" width="540" alt="34464a modules">](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md#inside-the-board)

Source · antmicro · 34464a · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB-C input](../../../../navigation/functional_block/connector/usb/type_c/README.md) | J1 · USB-C_GCT_USB4105-GF-A | [B1](../../../functional_block_connector_usb_type_c/example/example_0006/README.md) |
| [PD negotiation](../../../../navigation/functional_block/power_supply/usb_pd/README.md) | U1 · STUSB4500_QFN | [B2](../../../functional_block_power_supply_usb_pd/example/example_0001/README.md) |
| [VBUS switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | Q1 · SQS401EN-T1_BE3 | [B3](../../../functional_block_power_supply_load_switch/example/example_0038/README.md) |
| [Configuration bus](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0205/README.md) |
| [12 V stage](../../../../navigation/functional_block/power_supply/switching_converter/buck/README.md) | U2 · SIC477ED-T1-GE3 | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0003/README.md) |
| [5 V stage](../../../../navigation/functional_block/power_supply/switching_converter/buck/README.md) | U3 · AP62301Z6-7 | [B6](../../../functional_block_power_supply_switching_converter_buck/example/example_0004/README.md) |
| [3.3 V stage](../../../../navigation/functional_block/power_supply/switching_converter/buck/README.md) | U4 · AP62301Z6-7 | [B7](../../../functional_block_power_supply_switching_converter_buck/example/example_0005/README.md) |
| [Protected output](../../../../navigation/functional_block/connector/power/README.md) | J4 · Molex_Nano-Fit_1x2_1053131202 | [B8](../../../functional_block_connector_power/example/example_0038/README.md) |
| [Low-voltage header](../../../../navigation/functional_block/connector/power/README.md) | J3 · 4 pads · 1 mm | [B9](../../../functional_block_connector_power/example/example_0039/README.md) |
| [Supply indicators](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · LED_G_0603_LG_L29K-G2J1-24-Z | [B10](../../../functional_block_indicator_status_power/example/example_0382/README.md) |
| [Power delivery status](../../../../navigation/functional_block/indicator/status/README.md) | D6 · LED_G_0603_LG_L29K-G2J1-24-Z | [B11](../../../functional_block_indicator_status/example/example_0431/README.md) |
| [Test access](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TP_0.75mm_SMD | [B12](../../../functional_block_test_contact/example/example_1247/README.md) |
| [Mounting pad](../../../../navigation/functional_block/mechanical/mounting/README.md) | MP1 · MP_Pad3.5mm_Drill2.2mm | [B13](../../../functional_block_mechanical_mounting/example/example_0006/README.md) |
<!-- pattern-examples:end -->
