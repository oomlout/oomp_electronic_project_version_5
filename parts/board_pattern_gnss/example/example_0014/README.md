<!-- pattern-examples:start -->
# Adafruit Ultimate GPS USB C · example_0014

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b5b4)

[<img src="../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="53b5b4 modules">](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md#inside-the-board)

Source · adafruit · 53b5b4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | B1 · CR1220 | [B1](../../../functional_block_battery_backup/example/example_0002/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × YELLOW · RED | [B2](../../../functional_block_indicator_activity/example/example_0125/README.md), [B3](../../../functional_block_indicator_activity/example/example_0126/README.md), [B4](../../../functional_block_indicator_activity/example/example_0127/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3K<br>Input bypass C3 · Input bypass C7 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0019/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10uF | [B6](../../../functional_block_analog_capacitor/example/example_0177/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0178/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1K · 10K + 1 more | [B8](../../../functional_block_analog_rail_bias/example/example_0253/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0254/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/fgpmmopa6h/README.md) | U1 · FGPMMOPA6H<br>Local bypass C1 (inferred) · Local bypass C2 (inferred) | [B12](../../../functional_block_communication_gnss_fgpmmopa6h/example/example_0001/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp210x/README.md) | U3 · CP210X | [B13](../../../functional_block_communication_usb_uart_cp210x/example/example_0002/README.md) |
| [Coaxial](../../../../navigation/functional_block/connector/coaxial/README.md) | U$20 · U.FL | [B14](../../../functional_block_connector_coaxial/example/example_0007/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_0443/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · USB Type C | [B16](../../../functional_block_connector_usb/example/example_0063/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 10uF | [B19](../../../functional_block_power_supply_bypass/example/example_0239/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · Ferrite | [B20](../../../functional_block_power_supply_ferrite/example/example_0029/README.md) |
<!-- pattern-examples:end -->
