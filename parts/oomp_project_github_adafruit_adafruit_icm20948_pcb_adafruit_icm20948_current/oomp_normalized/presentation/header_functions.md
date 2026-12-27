# Adafruit ICM20948 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** U$21 compound source name MPU-9250_ICM20948. Q2/R2 span INT and SDO/ADR on two domains.

## JP1 · Shared clock and data

Shared clock and data pins expose I²C and part of the SPI interface. Chip select and SDO are separate.

[Highlight B1](functional_blocks.html#B1) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 1.8V | C6.1, C7.1, Q2.2 (G), Q2.5 (G), Q3.2 (G), Q3.5 (G), R1.1, R2.6 (2), R2.8 (2), R3.4 (1), R3.8 (2), R4.1 and 3 more in the pin evidence |
| 3 | GND | C3.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP3.3 and 4 more in the pin evidence |
| 6 | INT | Q2.6 (D), R2.4 (1) |
| 4 | SCK/SCL | CONN3.4 (SCL), CONN4.4 (SCL), Q3.3 (D), R3.6 (2) |
| 5 | SDI/SDA | CONN3.3 (SDA), CONN4.3 (SDA), Q3.6 (D), R3.7 (2) |
| 1 | VIN | C5.1, CONN3.2 (V+), CONN4.2 (V+), R2.5 (2), R2.7 (2), R3.2 (1), R3.3 (1), U1.1 (IN), U1.3 (EN) |

## JP3 · I²C access

Connect a controller to the clock and data pair · Exposes AUX_SCL, AUX_SDA, CS, FSYNC, GND, SDO/ADR · connects to U$21 MPU-9250_ICM20948

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | AUX_SCL | U$21.7 (AUX_CL) |
| 5 | AUX_SDA | U$21.21 (AUX_DA) |
| 1 | CS | D2.C |
| 6 | FSYNC | U$21.11 (FSYNC) |
| 3 | GND | C3.2, C5.2, C6.2, C7.2, CONN3.1 (GND), CONN3.MT1 (MT), CONN3.MT2 (MT), CONN4.1 (GND), CONN4.MT1 (MT), CONN4.MT2 (MT), D1.C, JP1.3 and 4 more in the pin evidence |
| 2 | SDO/ADR | Q2.3 (D), R2.2 (1), SJ1.1 |
