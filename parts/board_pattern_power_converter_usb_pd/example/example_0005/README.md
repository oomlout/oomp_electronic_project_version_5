<!-- pattern-examples:start -->
# PoE to USB-C PD adapter · example_0005

[board_pattern_power_converter_usb_pd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6)

[<img src="../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2579e6 modules">](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md#inside-the-board)

Source · antmicro · 2579e6 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [RJ45 power and data input](../../../../navigation/functional_block/connector/ethernet/README.md) | J1 · Bus_RJ45_5-2337992-8 | [B1](../../../functional_block_connector_ethernet/example/example_0009/README.md) |
| [TPS2372 power entry](../../../../navigation/functional_block/power_supply/poe/README.md) | U1 · TPS2372-3RGWR | [B2](../../../functional_block_power_supply_poe/example/example_0005/README.md) |
| [28 V converter](../../../../navigation/functional_block/power_supply/converter/README.md) | U4 · IEA48003A280V-001-R | [B3](../../../functional_block_power_supply_converter/example/example_0001/README.md) |
| [Adjustable VBUS buck](../../../../navigation/functional_block/power_supply/switching_converter/buck/README.md) | U2 · LV14540DDAR<br>Input bypass C3 · Input bypass C4 · Input bypass C5 · Input bypass C6 | [B4](../../../functional_block_power_supply_switching_converter_buck/example/example_0008/README.md) |
| [5 V buck](../../../../navigation/functional_block/power_supply/switching_converter/buck/README.md) | U7 · LV14540DDAR<br>Input bypass C17 · Input bypass C18 · Input bypass C19 · Input bypass C20 | [B5](../../../functional_block_power_supply_switching_converter_buck/example/example_0009/README.md) |
| [3.3 V regulator](../../../../navigation/functional_block/power_supply/regulator/README.md) | U11 · AP7366-33W5-7 | [B6](../../../functional_block_power_supply_regulator/example/example_0001/README.md) |
| [TPS65987 USB PD controller](../../../../navigation/functional_block/communication/usb/power_delivery/README.md) | U6 · TPS65987DDHRSHR | [B7](../../../functional_block_communication_usb_power_delivery/example/example_0001/README.md) |
| [Shared configuration flash](../../../../navigation/functional_block/memory/flash/spi/README.md) | U9 · W25Q80DV_SOIC-8<br>Local bypass C32 | [B8](../../../functional_block_memory_flash_spi/example/example_0008/README.md) |
| [FT4232H bridge](../../../../navigation/functional_block/communication/usb_bridge/README.md) | U5 · FT4232H_VQFN | [B9](../../../functional_block_communication_usb_bridge/example/example_0001/README.md) |
| [INA230 output monitor](../../../../navigation/functional_block/sensor/current/README.md) | U3 · INA230AIRGTR | [B10](../../../functional_block_sensor_current/example/example_0001/README.md) |
| [USB-C output](../../../../navigation/functional_block/connector/usb/type_c/README.md) | J3 · USB-C_GCT_USB4105-GF-A | [B11](../../../functional_block_connector_usb_type_c/example/example_0007/README.md) |
| [RJ45 data output](../../../../navigation/functional_block/connector/ethernet/README.md) | J2 · Bus_RJ45_7499111121A | [B12](../../../functional_block_connector_ethernet/example/example_0010/README.md) |
| [Fan controller](../../../../navigation/functional_block/drive/fan/README.md) | U14 · MAX31740ATA+T<br>Local bypass C45 | [B13](../../../functional_block_drive_fan/example/example_0001/README.md) |
| [Mounting and grounding](../../../../navigation/functional_block/mechanical/mounting/README.md) | MP1 · MP_Pad5.4mm_Drill2.7mm | [B14](../../../functional_block_mechanical_mounting/example/example_0007/README.md) |
| [Measurement points](../../../../navigation/functional_block/test/point/README.md) | TP2 · TP_0.75mm_SMD | [B15](../../../functional_block_test_point/example/example_0002/README.md) |
<!-- pattern-examples:end -->
