# Spark Fun IMU Breakout ICM 20948 · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## J3 · IMU host bus options

SCL/SCLK and SDA/SDI share J1 and J2. AD0/SDO and CS complete the SPI option. Grounding AD0 via JP2 precludes SPI per sheet. VIN and GND are exposed.

[Highlight B12](functional_blocks.html#B12) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AD0/SDO_VIN | JP2.2, Q4.3 (D), R13.1 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, J1.1, J2.1, J4.1, JP2.1, JP5.1, U2.18 (GND), U2.20 (GND), U3.2 (GND) |
| 4 | SCL/SCLK_VIN | J1.4, J2.4, Q6.3 (D), R15.1 |
| 3 | SDA/SDI_VIN | J1.3, J2.3, Q8.3 (D), R17.1 |
| 2 | VIN | C4.1, J1.2, J2.2, J4.6, JP3.2, JP4.2, R11.2, R13.2, R23.2, R25.2, U3.1 (IN), U3.3 (EN) |
| 6 | ~{CS}_VIN | Q2.3 (D), R11.1 |

## J4 · IMU auxiliary bus and timing

AUX_DA and AUX_CL reach U2 via Q10 and Q12 with JP3 pull-up options. FSYNC and INT use Q14 and Q16. VIN and GND are present.

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 5 | AUX_CL_VIN | Q12.3 (D), R21.1 |
| 4 | AUX_DA_VIN | Q10.3 (D), R19.1 |
| 3 | FSYNC_VIN | Q14.3 (D), R23.1 |
| 1 | GND | C1.2, C2.2, C3.2, C4.2, J1.1, J2.1, J3.1, JP2.1, JP5.1, U2.18 (GND), U2.20 (GND), U3.2 (GND) |
| 2 | INT_VIN | Q16.3 (D), R25.1 |
| 6 | VIN | C4.1, J1.2, J2.2, J3.2, JP3.2, JP4.2, R11.2, R13.2, R23.2, R25.2, U3.1 (IN), U3.3 (EN) |
