# Spark Fun RTK Facet Display SD · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · OLED and sensor I²C

ESP_21/SDA and ESP_22/SCL reach J1, OLED1 and U13. SD signals use J1 separately.

[Highlight B10](functional_blocks.html#B10) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C4.1, C6.1, C8.1, C16.1, C28.1, J1.3, J1.4, J2.4 (VCC), OLED1.6 (VBAT), OLED1.8 (VDD), OLED1.9 (BS1), R2.1 and 6 more in the pin evidence |
| 3 | ESP_21/SDA | J1.10, OLED1.17 (D1/MOSI), OLED1.18 (D2), U13.4 (SDA/SDI/SDO) |
| 4 | ESP_22/SCL | J1.9, OLED1.16 (D0/SCK), U13.1 (SCL/SPC) |
| 1 | GND | C1.2, C4.2, C5.2, C6.2, C7.2, C8.2, C16.2, C28.2, J1.1, J2.10 (GND), J2.11 (GND), J2.12 (GND) and 16 more in the pin evidence |
