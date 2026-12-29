<!-- pattern-examples:start -->
# cryptocape · example_0001

[board_pattern_security](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5ced6c)

[<img src="../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5ced6c modules">](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md#inside-the-board)

Source · sparkfun · 5ced6c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 4.7k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0193/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · GREEN | [B2](../../../functional_block_indicator_activity/example/example_0597/README.md) |
| [Realtime](../../../../navigation/functional_block/clock/realtime/ds3231/README.md) | RTC1 · DS3231M | [B3](../../../functional_block_clock_realtime_ds3231/example/example_0005/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U2 · ATMEGA328P<br>Local bypass C10 (inferred) · Local bypass C14 | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0021/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 4.7k · 2 × 10k + 1 more | [B5](../../../functional_block_analog_rail_bias/example/example_1299/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_1301/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_1302/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1303/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1304/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1300/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BAT1 · 3V | [B11](../../../functional_block_battery_backup/example/example_0014/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 33mhz · 8MHZ<br>Local bypass C13 (inferred) · Local bypass C2 (inferred) · Local bypass C5 (inferred) | [B12](../../../functional_block_clock_crystal/example/example_0114/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1167/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1166/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1166/README.md), [B13](../../../functional_block_clock_crystal/example/example_0115/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | Clears A0 · Clears A1 | [B14](../../../functional_block_configuration_strap/example/example_0679/README.md), [B15](../../../functional_block_configuration_strap/example/example_0680/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 4 × 2 pads · 2.54 mm · 4 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_1943/README.md), [B17](../../../functional_block_connector_header/example/example_1944/README.md), [B20](../../../functional_block_connector_header/example/example_1947/README.md), [B22](../../../functional_block_connector_header/example/example_1949/README.md), [B23](../../../functional_block_connector_header/example/example_1950/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP7 · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1945/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP8 · 2 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1946/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP5 · 11 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1948/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | U$2 · 92 pads | [B24](../../../functional_block_connector_header_beaglebone/example/example_0001/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J1 · 2 × 3 · 2.54 mm | [B25](../../../functional_block_connector_header_isp/example/example_0008/README.md) |
| [Eeprom](../../../../navigation/functional_block/memory/eeprom/README.md) | U3 · EEPROM-I2CSMD<br>Local bypass C1 (inferred) | [B26](../../../functional_block_memory_eeprom/example/example_0010/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_1105/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF · 3 × 2200pf + 1 more | [B27](../../../functional_block_power_supply_bypass/example/example_1166/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1167/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1167/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1167/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/README.md) | ATAES132 · ATECC108 + 1 more | [B39](../../../functional_block_security_authentication/example/example_0005/README.md), [B40](../../../functional_block_security_authentication/example/example_0006/README.md), [B41](../../../functional_block_security_authentication/example/example_0007/README.md) |
| [Tpm](../../../../navigation/functional_block/security/tpm/README.md) | TPM1 · AT97SC3204T | [B42](../../../functional_block_security_tpm/example/example_0001/README.md) |
<!-- pattern-examples:end -->
