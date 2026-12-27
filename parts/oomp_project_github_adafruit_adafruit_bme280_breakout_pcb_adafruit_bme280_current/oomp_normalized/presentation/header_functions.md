# Adafruit BME280 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP2 · I²C access + SPI access

Exposes 3.3V, 5.0V, CS_5V, GND, SCK/SCL_5V, SDI/SDA_5V, SDO/ADR_3V · connects to D2 1N4148 / Q3 BSS138

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/header/i2c_spi_seven`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C3.1, Q3.1 (G), Q4.1 (G), R1.2, R2.2, R4.2, U1.6 (VDDIO), U1.8 (VDD), U2.5 (OUT) |
| 1 | 5.0V | C1.1, R7.2, R8.2, U2.1 (IN), U2.3 (EN) |
| 7 | CS_5V | D2.C |
| 3 | GND | C1.2, C3.2, U1.1 (GND), U1.7 (GND), U2.2 (GND) |
| 4 | SCK/SCL_5V | Q3.3 (D), R7.1 |
| 6 | SDI/SDA_5V | Q4.3 (D), R8.1 |
| 5 | SDO/ADR_3V | R4.1, U1.5 (SDO) |
