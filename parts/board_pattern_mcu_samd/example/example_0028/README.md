<!-- pattern-examples:start -->
# Adafruit Grand Central M4 Express · example_0028

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f63960)

[<img src="../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f63960 modules">](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md#inside-the-board)

Source · adafruit · f63960 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Input](../../../../navigation/functional_block/power_supply/input/README.md) | 2 × DMP3098L-7 | [B1](../../../functional_block_power_supply_input/example/example_0002/README.md), [B2](../../../functional_block_power_supply_input/example/example_0003/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | RESET0 · EVQQ 6mm | [B3](../../../functional_block_programming_reset/example/example_0094/README.md) |
| [Indicator network](../../../../navigation/functional_block/indicator/status/README.md) | ON0 · GREEN | [B4](../../../functional_block_indicator_status/example/example_0355/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | X4 · 32.768 | [B5](../../../functional_block_clock_crystal/example/example_0064/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/samd51/README.md) | U$1 · SAMD51PXXA | [B6](../../../functional_block_controller_microcontroller_samd51/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · NCP1117ST50T3G | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0024/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C11 · Output bypass C13 · Output bypass C3 · Output bypass C6 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0068/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × .1u · 10uF + 1 more | [B9](../../../functional_block_analog_capacitor/example/example_0221/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0225/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0227/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0222/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10K · 1K | [B13](../../../functional_block_analog_rail_bias/example/example_0313/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0314/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | AREF_3V · SOLDERJUMPERCLOSED | [B15](../../../functional_block_configuration_strap/example/example_0160/README.md), [B16](../../../functional_block_configuration_strap/example/example_0398/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/barrel/README.md) | X5 · 2.1mm | [B17](../../../functional_block_connector_barrel/example/example_0005/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 3 × 8 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1233/README.md), [B19](../../../functional_block_connector_header/example/example_1234/README.md), [B22](../../../functional_block_connector_header/example/example_1235/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 8 pads · 2.54 mm · 10 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_1045/README.md), [B23](../../../functional_block_connector_header/example/example_1047/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | POWER0 · 8 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1046/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | ICSP0 · 2 × 3 · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_1049/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | JP1 · 1 pads | [B25](../../../functional_block_connector_header/example/example_0546/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP2 · 2 × 18 · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1236/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X2 · 2 × 5 · 1.27 mm | [B27](../../../functional_block_connector_header_swd/example/example_0008/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · 20329 | [B28](../../../functional_block_connector_usb/example/example_0164/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B3535 | [B29](../../../functional_block_indicator_addressable_led/example/example_0088/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · GD25Q64 | [B30](../../../functional_block_memory_flash/example/example_0034/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · microsd | [B31](../../../functional_block_memory_removable/example/example_0056/README.md) |
| [Bulk capacitor](../../../../navigation/functional_block/power_supply/bulk_capacitor/README.md) | PC2 · 47uF+/6.3V+ | [B32](../../../functional_block_power_supply_bulk_capacitor/example/example_0001/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 12 × .1u | [B33](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0451/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0451/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 0.1uF | [B45](../../../functional_block_power_supply_bypass/example/example_0452/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB2 · FERRITE | [B46](../../../functional_block_power_supply_ferrite/example/example_0112/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 10uH | [B47](../../../functional_block_power_supply_inductor/example/example_0025/README.md) |
<!-- pattern-examples:end -->
