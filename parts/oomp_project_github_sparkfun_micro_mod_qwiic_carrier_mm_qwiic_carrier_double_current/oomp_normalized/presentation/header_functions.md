# MM Qwiic Carrier Double · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J4 · Battery access

Access the battery connections · Exposes GND, V_BATT

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 22 more in the pin evidence |
| 1 | V_BATT | C3.1, D3.A, J3.2 (+), U1.3 (VBAT) |

## J6 · SPI access

Access the synchronous serial bus · Exposes 3.3V, D0, D1, GND, I2C_!INT!, SPI_CIPO, SPI_COPI and more · connects to J15 MICROMOD-2222-C

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | J2.2, J5.2, J15.2 (3.3V), J15.74 (3.3V), JP4.2, MEAS0.2, MEAS0.4 (2) |
| 4 | D0 | J15.10 (D0) |
| 5 | D1 | J15.18 (D1/CAM_TRIG) |
| 2 | GND | C1.2, C2.-, C3.2, C4.2, C9.2, C10.2, C11.2, C13.2, D1.A, D2.C, H5.1, J1.GND and 22 more in the pin evidence |
| 3 | I2C_!INT! | J15.16 (I2C_~{INT}) |
| 6 | SPI_CIPO | J15.61 (SPI_SDI) |
| 7 | SPI_COPI | J15.59 (SPI_SDO) |
| 8 | SPI_SCK | J15.57 (SPI_SCK) |
| 9 | SPI_!CS! | J15.55 (SPI_~{CS}) |
