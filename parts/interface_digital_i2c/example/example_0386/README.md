<!-- atlas-category:start -->
# I²C · cryptocape

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0386 · 5ced6c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/README.md) · [Board pattern](../../../board_pattern_shield_security/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_cape_cryptocape_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 86.36 × 54.61 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| AES1 | ATAES132 | 5 → I2C2_SDA, 6 → I2C2_SCL | Signal names on the same device | [B39](../../../functional_block_security_authentication/example/example_0005/README.md) |
| ECC1 | ATECC108 | 5 → I2C2_SDA, 6 → I2C2_SCL | Signal names on the same device | [B40](../../../functional_block_security_authentication/example/example_0006/README.md) |
| JP7 | M02PTH | 1 → I2C2_SCL, 2 → I2C2_SDA | Signal names on the same connector | [B18](../../../functional_block_connector_header/example/example_1945/README.md) |
| RTC1 | DS3231M | 7 → I2C2_SDA, 8 → I2C2_SCL | Signal names on the same device | [B3](../../../functional_block_clock_realtime_ds3231/example/example_0005/README.md) |
| SHA1 | ATSHA204 | 5 → I2C2_SDA, 6 → I2C2_SCL | Signal names on the same device | [B41](../../../functional_block_security_authentication/example/example_0007/README.md) |
| TPM1 | AT97SC3204T | 1 → I2C2_SDA, 2 → I2C2_SCL | Signal names on the same device | [B42](../../../functional_block_security_tpm/example/example_0001/README.md) |
| U$2 | BEAGLE_BONE_BLACK_CAPE | P9.19 → I2C2_SCL, P9.20 → I2C2_SDA | Signal names on the same connector | [B24](../../../functional_block_connector_header_beaglebone/example/example_0001/README.md) |
| U2 | ATMEGA328P | 27 → I2C2_SDA, 28 → I2C2_SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0021/README.md) |
| U3 | EEPROM-I2CSMD | 5 → I2C2_SDA, 6 → I2C2_SCL | Signal names on the same device | [B26](../../../functional_block_memory_eeprom/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on cryptocape](summary.svg)](summary.svg)
<!-- atlas-category:end -->
